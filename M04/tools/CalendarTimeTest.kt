package hu.omegacode.meetingnotes

import java.time.ZoneId

fun main() {
    val zone = ZoneId.of("Europe/Budapest")
    val midnight = checkNotNull(CalendarTime.parse("2026-12-12T22:45:00Z", 60, zone))
    check(midnight.start.hour == 23 && midnight.end.hour == 0 && midnight.end.dayOfMonth == 13)
    check(CalendarTime.parse("2026-12-12T23:45+01:00", 60, zone) == midnight)
    check(CalendarTime.parse("2026-03-29T02:30", 30, zone) == null)
    check(CalendarTime.parse("2026-10-25T02:30", 30, zone) == null)
    check(CalendarTime.parse("2026-03-29T01:45+01:00", 30, zone)?.end?.hour == 3)
    check(CalendarTime.parse("2026-12-12T10:00", 0, zone) == null)
    check(CalendarTime.parse("invalid", 60, zone) == null)
    println("7/7 OK")
}
