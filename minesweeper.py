import itertools
import random


class Minesweeper():
    """Minesweeper game representation."""

    def __init__(self, height=8, width=8, mines=8):
        self.height = height
        self.width = width
        self.mines = set()

        # Initialize an empty board
        self.board = []
        for i in range(self.height):
            row = []
            for j in range(self.width):
                row.append(False)
            self.board.append(row)

        # Place mines randomly
        while len(self.mines) != mines:
            i = random.randrange(height)
            j = random.randrange(width)

            if not self.board[i][j]:
                self.mines.add((i, j))
                self.board[i][j] = True

        self.mines_found = set()

    def print(self):
        """Print a text representation of the board."""
        for i in range(self.height):
            print("--" * self.width + "-")

            for j in range(self.width):
                if self.board[i][j]:
                    print("|X", end="")
                else:
                    print("| ", end="")

            print("|")

        print("--" * self.width + "-")

    def is_mine(self, cell):
        """Return whether a cell contains a mine."""
        i, j = cell
        return self.board[i][j]

    def nearby_mines(self, cell):
        """Return the number of mines neighboring a cell."""
        count = 0

        for i in range(cell[0] - 1, cell[0] + 2):
            for j in range(cell[1] - 1, cell[1] + 2):
                if (i, j) == cell:
                    continue

                if 0 <= i < self.height and 0 <= j < self.width:
                    if self.board[i][j]:
                        count += 1

        return count

    def won(self):
        """Return whether all mines have been found."""
        return self.mines_found == self.mines


class Sentence():
    """Logical statement about a Minesweeper game."""

    def __init__(self, cells, count):
        self.cells = set(cells)
        self.count = count

    def __eq__(self, other):
        return self.cells == other.cells and self.count == other.count

    def __str__(self):
        return f"{self.cells} = {self.count}"

    def known_mines(self):
        """Return all cells in the sentence known to be mines."""
        if len(self.cells) == self.count:
            return set(self.cells)

        return set()

    def known_safes(self):
        """Return all cells in the sentence known to be safe."""
        if self.count == 0:
            return set(self.cells)

        return set()

    def mark_mine(self, cell):
        """Update the sentence when a cell is known to be a mine."""
        if cell in self.cells:
            self.cells.remove(cell)
            self.count -= 1

    def mark_safe(self, cell):
        """Update the sentence when a cell is known to be safe."""
        if cell in self.cells:
            self.cells.remove(cell)


class MinesweeperAI():
    """Minesweeper game player."""

    def __init__(self, height=8, width=8):
        self.height = height
        self.width = width

        # Cells already clicked
        self.moves_made = set()

        # Cells whose status is known
        self.mines = set()
        self.safes = set()

        # Logical sentences known to be true
        self.knowledge = []

    def mark_mine(self, cell):
        """Mark a cell as a mine and update all sentences."""
        self.mines.add(cell)

        for sentence in self.knowledge:
            sentence.mark_mine(cell)

    def mark_safe(self, cell):
        """Mark a cell as safe and update all sentences."""
        self.safes.add(cell)

        for sentence in self.knowledge:
            sentence.mark_safe(cell)

    def _infer(self):
        """Apply direct and subset inference until no changes occur."""
        changed = True

        while changed:
            changed = False

            # Infer cells directly from existing sentences
            for sentence in list(self.knowledge):
                for cell in sentence.known_mines():
                    if cell not in self.mines:
                        self.mark_mine(cell)
                        changed = True

                for cell in sentence.known_safes():
                    if cell not in self.safes:
                        self.mark_safe(cell)
                        changed = True

            # Infer new sentences using the subset rule
            new_sentences = []
            sentences = list(self.knowledge)

            for first, second in itertools.combinations(sentences, 2):
                if first.cells < second.cells:
                    subset = first
                    superset = second
                elif second.cells < first.cells:
                    subset = second
                    superset = first
                else:
                    continue

                cells = superset.cells - subset.cells
                count = superset.count - subset.count
                inferred = Sentence(cells, count)

                if (
                    cells
                    and inferred not in self.knowledge
                    and inferred not in new_sentences
                ):
                    new_sentences.append(inferred)

            if new_sentences:
                self.knowledge.extend(new_sentences)
                changed = True

    def add_knowledge(self, cell, count):
        """Add knowledge from a revealed safe cell and its mine count."""
        # Mark the cell as visited and safe
        self.moves_made.add(cell)
        self.mark_safe(cell)

        # Collect neighboring cells whose status is still unknown
        neighbors = set()

        for i in range(cell[0] - 1, cell[0] + 2):
            for j in range(cell[1] - 1, cell[1] + 2):
                neighbor = (i, j)

                if neighbor == cell:
                    continue

                if not (
                    0 <= i < self.height
                    and 0 <= j < self.width
                ):
                    continue

                if neighbor in self.mines:
                    count -= 1
                elif neighbor not in self.safes:
                    neighbors.add(neighbor)

        # Add the new sentence if it is not already known
        sentence = Sentence(neighbors, count)

        if sentence not in self.knowledge:
            self.knowledge.append(sentence)

        # Draw all possible inferences
        self._infer()

    def make_safe_move(self):
        """Return a known-safe move that has not already been made."""
        for cell in sorted(self.safes):
            if cell not in self.moves_made:
                return cell

        return None

    def make_random_move(self):
        """Return a random unvisited cell that is not a known mine."""
        available = [
            (i, j)
            for i in range(self.height)
            for j in range(self.width)
            if (i, j) not in self.moves_made
            and (i, j) not in self.mines
        ]

        if available:
            return random.choice(available)

        return None