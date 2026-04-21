var sol =
   [[0, 7, 0, 2, 3, 8, 0, 0, 0],
    [0, 0, 0, 7, 4, 0, 8, 0, 9],
    [0, 6, 8, 1, 0, 9, 0, 0, 2],
    [0, 3, 5, 4, 0, 0, 0, 0, 8],
    [6, 0, 7, 8, 0, 2, 5, 0, 1],
    [8, 0, 0, 0, 0, 5, 7, 6, 0],
    [2, 0, 0, 6, 0, 3, 1, 9, 0],
    [7, 0, 9, 0, 2, 1, 0, 0, 0],
    [0, 0, 0, 9, 7, 4, 0, 8, 0]];

/********* printBoard implementation ********/
/* Iterates through the 9x9 array 'sol' and updates the HTML table cells.
   Matches array indices (0-8) to HTML IDs (r11-r99). */

var printBoard = function () {   
    for (var i = 0; i < 9; i++) {
        for (var j = 0; j < 9; j++) {
            // IDs -> (r11, r12...) add 1 to loop counters
            var cellId = "r" + (i + 1) + (j + 1);
            document.getElementById(cellId).innerText = sol[i][j];
        }
    }
};


var loadNewPuzzle = function() {
    fetch('https://sudoku-api.vercel.app/api/dosuku')
        .then(response => response.json())
        .then(data => {
            console.log(data); //printint the JSON to console
            sol = data.newboard.grids[0].value;//9x9 grid
            printBoard(); //displaying the new puzzle on the screen
        });
};


// --- STARTER CODE BELOW (Do not change) ---

//checking if the value is in the row
var isInRow = function(row, number) {    
    for (var col = 0; col < 9; col++) {
        if (sol[row][col] == number) {
            return true;
        }
    }
    return false;
};

//checking if the value is in the column
var isInCol = function(col, number) {    
    for (var row = 0; row < 9; row++) {
        if (sol[row][col] == number) {
            return true;
        }
    }     
    return false;
};

//checking if the value is in its 3x3 box
var isInBox = function(row, col, number) {
    var r = row - row % 3;
    var c = col - col % 3;

    for (var i = r; i < r + 3; i++) {
        for (var j = c; j < c + 3; j++) {            
            if (sol[i][j] == number) {
                return true;
            }
        }
    }
    return false;
};

var isOk = function(row, col, number) {
    return !isInRow(row,number) && !isInCol(col,number) && !isInBox(row, col, number);
}

var solve = function () {
    for (var row = 0; row < 9; row++) {
        for (var col = 0; col < 9; col++) {
            if (sol[row][col] == 0) {
                for (var number = 1; number <= 9; number++) {
                    if (isOk(row, col, number)) {
                        sol[row][col] = number;
                        if (solve()) {
                            return true;
                        } else {
                            sol[row][col] = 0;
                        }
                    }
                }
                return false;
            }
        }
    }
    printBoard();
    return true;
};

//iitial call to display the board when the page loads
printBoard();