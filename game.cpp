#include <iostream>
using namespace std;

int main() {
    int player, computer;
    int playerScore = 0, computerScore = 0;

    cout << "🎮 OSHADHA'S ROCK PAPER SCISSORS!" << endl;
    cout << "1 = Rock, 2 = Paper, 3 = Scissors" << endl;
    cout << "--------------------------------" << endl;

    for (int round = 1; round <= 3; round++) {
        cout << "\nRound " << round << " - Enter your choice: ";
        cin >> player;

        computer = rand() % 3 + 1;

        cout << "Computer chose: " << computer << endl;

        if (player == computer) {
            cout << "Draw! 🤝" << endl;
        } else if ((player == 1 && computer == 3) ||
                   (player == 2 && computer == 1) ||
                   (player == 3 && computer == 2)) {
            cout << "You WIN this round! 🎉" << endl;
            playerScore++;
        } else {
            cout << "Computer Wins! 😢" << endl;
            computerScore++;
        }
    }

    cout << "\n========== FINAL SCORE ==========" << endl;
    cout << "You: " << playerScore << " - Computer: " << computerScore << endl;

    if (playerScore > computerScore) {
        cout << "🏆 YOU ARE THE CHAMPION! Made by Oshadha!" << endl;
    } else {
        cout << "Try again! You can do it!" << endl;
    }

    cout << "Future Game Developer in Turkey 🇹🇷";
    return 0;
}
