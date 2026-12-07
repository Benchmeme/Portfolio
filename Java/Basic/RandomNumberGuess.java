package JavaTesting;

import java.util.Scanner;

public class GuessNumber {
    public static void main(String[] args) {

        Scanner scanner = new Scanner(System.in);
        int Guesses = 0;

        int randomNum = (int)(Math.random()* 101);
        System.out.println("Guess the random number?");
        int numberGuess = scanner.nextInt();
        while (numberGuess != randomNum) {
            if (numberGuess > randomNum) {
                System.out.println("Go lower!");
            }
            if (numberGuess < randomNum) {
                System.out.println("Go higher!");
            }
            System.out.println("Guess the random number?");
            Guesses = Guesses + 1;

            numberGuess = scanner.nextInt();
        }
        Guesses = Guesses + 1;
        System.out.println("Guessed "+randomNum+" in "+Guesses+" tries!");
    }
}
