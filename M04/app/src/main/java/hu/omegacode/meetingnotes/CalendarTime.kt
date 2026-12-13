package hu.omegacode.meetingnotes

import java.time.*

internal data class CalendarTime(val start: ZonedDateTime, val end: ZonedDateTime) {
    companion object {
        fun parse(raw: String, minutes: Int, zone: ZoneId = ZoneId.systemDefault()): CalendarTime? {
            if (minutes !in 1..1440) return null
            val value = raw.trim().replace(' ', 'T')
            return runCatching {
                val instant = runCatching { OffsetDateTime.parse(value).toInstant() }.getOrElse {
                    val local = LocalDateTime.parse(value)
                    val offset = zone.rules.getValidOffsets(local).singleOrNull() ?: return null
                    local.toInstant(offset)
                }
                val start = instant.atZone(zone)
                val end = start.plusMinutes(minutes.toLong())
                if (start.year !in 1..9999 || end.year !in 1..9999) return null
                CalendarTime(start, end)
            }.getOrNull()
        }
    }
}
