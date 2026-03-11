import time


def parse_iso8601(timestamp: str) -> time.struct_time:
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

    return (hour, minute, time.mktime((year, month, mday, hour, minute, second, 0, 0)))


def is_dst(year, month, day, weekday):
    # DST: 2nd Sunday in March → 1st Sunday in November
    if month < 3 or month > 11:
        return False
    if month > 3 and month < 11:
        return True
    if month == 3:
        second_sunday = (
            8 + (6 - time.localtime(time.mktime((year, 3, 1, 0, 0, 0, 0, 0)))[6]) % 7
        )
        return day >= second_sunday
    if month == 11:
        first_sunday = (
            1 + (6 - time.localtime(time.mktime((year, 11, 1, 0, 0, 0, 0, 0)))[6]) % 7
        )
        return day < first_sunday


def get_time():
    t = time.localtime()
    offset = -4 if is_dst(t[0], t[1], t[2], t[6]) else -5
    return time.localtime(time.time() + offset * 3600)
