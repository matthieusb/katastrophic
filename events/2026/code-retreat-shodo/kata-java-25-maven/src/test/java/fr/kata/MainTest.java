package fr.kata;


import org.junit.jupiter.api.*;
import org.junit.jupiter.api.extension.ExtendWith;

import java.time.LocalDate;
import java.time.LocalDateTime;
import java.time.LocalTime;
import java.util.List;

import static org.assertj.core.api.Assertions.*;

@DisplayName("Main Test")
@DisplayNameGeneration(DisplayNameGenerator.ReplaceUnderscores.class)
public class MainTest {
    @Test
    public void ShouldSucceed() {
        assertThat(1).isEqualTo(1);
    }
}
