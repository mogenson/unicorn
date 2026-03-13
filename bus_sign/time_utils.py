import time
import ntptime
import machine


def parse_iso8601(timestamp: str) -> tuple[int, int, int]:
    # Handles: "2026-03-08T14:32:10" or "2026-03-08T14:32:10.123456"
    timestamp = timestamp.split(".")[0]  # strip subseconds
    timestamp = timestamp.replace("T", "-").replace(":", "-")
    parts = timestamp.split("-")

    year = int(parts[0])
    month = int(parts[1])
    mday = int(parts[2])
    hour = int(parts[3])
    minute = int(parts[4])
    second = int(parts[5])

    return (
        hour,
        minute,
        int(time.mktime((year, month, mday, hour, minute, second, 0, 0, -1))),
    )


def nyc_offset():
    t = time.localtime()
    year, month, day = t[0], t[1], t[2]

    if month < 3 or month > 11:
        return -5
    if 3 < month < 11:
        return -4

    # Second Sunday in March, first Sunday in November
    if month == 3:
        second_sun = (
            8 + (6 - time.localtime(time.mktime((year, 3, 1, 0, 0, 0, 0, 0, 0)))[6]) % 7
        )
        return -4 if day >= second_sun else -5
    if month == 11:
        first_sun = (
            1
            + (6 - time.localtime(time.mktime((year, 11, 1, 0, 0, 0, 0, 0, 0)))[6]) % 7
        )
        return -5 if day >= first_sun else -4


def set_local_time():
    # sync RTC to UTC
    ntptime.settime()

    local_time = time.localtime(time.time() + nyc_offset() * 3600)

    # machine.RTC().datetime() takes (year, month, mday, weekday, hour, minute, second, subseconds)
    # time.localtime() returns (year, month, mday, hour, minute, second, weekday, yearday)
    # Note the different field order — weekday and hour are swapped, and weekday is 0-based vs 1-based
    rtc = machine.RTC()
    rtc.datetime(
        (
            local_time[0],  # year
            local_time[1],  # month
            local_time[2],  # mday
            local_time[6]
            + 1,  # weekday: localtime is 0-based (Mon=0), RTC is 1-based (Mon=1)
            local_time[3],  # hour
            local_time[4],  # minute
            local_time[5],  # second
            0,  # subseconds
        )
    )
