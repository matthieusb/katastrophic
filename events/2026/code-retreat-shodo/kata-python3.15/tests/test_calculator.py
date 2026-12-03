from dataclasses import dataclass

from assertpy import assert_that

from kata.calculator import add, substract


def test_add():
    assert add(1, 2) == 3
def test_subtract():
    assert_that(substract(5, 3)).is_equal_to(2)


@dataclass(frozen=True)
class Cell:
    liveness: bool

    def is_alive(self):
        return self.liveness

    @staticmethod
    def alive():
        return Cell(True)

    @staticmethod
    def dead():
        return Cell(False)

@dataclass(frozen=True)
class Neighbours:
    cells: list[Cell]



def next_iteration(cell, neighbours):
    alive_neighbours = number_of_alive_neighbours(neighbours)

    if cell.is_alive():
        return 2 <= alive_neighbours <= 3
    else:
        return alive_neighbours == 3

def number_of_alive_neighbours(neighbours) -> int:
    alive_neighbours = 0

    for other_cell in neighbours:
        if other_cell.is_alive():
            alive_neighbours += 1
    return alive_neighbours

def test_cell_should_die_with_lees_than_2_alive_neighbours():
    cell_after_iteration = next_iteration(Cell.alive(), [Cell.alive()])
    assert_that(cell_after_iteration).is_false()

def test_cell_should_survive_with_2_or_3_neighbours():
    cell_after_iteration = next_iteration(Cell.alive(), [Cell.alive(), Cell.alive()])
    cell_after_iteration_3 = next_iteration(Cell.alive(), [Cell.alive(), Cell.alive()])

    assert_that(cell_after_iteration).is_true()
    assert_that(cell_after_iteration_3).is_true()

def test_cell_should_die_with_more_than_3_alive_neighbours():
    cell_after_iteration = next_iteration(Cell.alive(), [Cell.alive() for i in range(4)])
    assert_that(cell_after_iteration).is_false()

def test_cell_should_resurrect_like_jesus_with_exactly_3_alive_neighbours():
    cell_after_iteration = next_iteration(Cell.dead(), [Cell.alive() for i in range(3)])
    assert_that(cell_after_iteration).is_true()
