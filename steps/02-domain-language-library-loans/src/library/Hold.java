package library;

import java.time.LocalDateTime;

/** A member waiting for any copy of a title (glossary: Hold). */
public record Hold(Member member, Title title, LocalDateTime placedAt) {}
