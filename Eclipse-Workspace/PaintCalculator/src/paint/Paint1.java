package paint;

import java.util.InputMismatchException;
import java.util.Scanner;

public class Paint1 {

    public static void main(String[] args) {
        Scanner scnr = new Scanner(System.in);
        double wallHeight = 0.0;
        double wallWidth = 0.0;
        double wallArea = 0.0;
        double gallonsPaintNeeded = 0.0;
        
        final double squareFeetPerGallons = 350.0;
        
        // Implement a do-while loop to ensure input is valid for wall height
        do {
            try {
                // Prompt user to input wall's height
                System.out.println("Enter wall height (feet): ");
                wallHeight = scnr.nextDouble();
                
                // Input validation: Height must be a positive number
                if (wallHeight <= 0) {
                    System.out.println("Invalid input. Please enter a positive number.");
                }
            } catch (InputMismatchException e) {
                System.out.println("Invalid input. Please enter a valid number.");
                scnr.next(); // Clear the invalid input from the scanner
                wallHeight = 0; // Reset to ensure the loop continues
            }
        } while (wallHeight <= 0);

        // Implement a do-while loop to ensure input is valid for wall width
        do {
            try {
                // Prompt user to input wall's width
                System.out.println("Enter wall width (feet): ");
                wallWidth = scnr.nextDouble(); // FIX 1: Was incorrectly assigning to wallHeight
                
                // Input validation: Width must be a positive number
                if (wallWidth <= 0) {
                    System.out.println("Invalid input. Please enter a positive number.");
                }
            } catch (InputMismatchException e) {
                System.out.println("Invalid input. Please enter a valid number.");
                scnr.next(); // Clear the invalid input
                wallWidth = 0; // Reset to ensure loop continues
            }
        } while (wallWidth <= 0);

        // Calculate and output wall area
        wallArea = wallHeight * wallWidth;
        // FIX 2: Correctly include the calculated wallArea in the output string
        System.out.println("Wall area: " + wallArea + " square feet");

        // Calculate and output the amount of paint (in gallons) needed to paint the wall
        gallonsPaintNeeded = wallArea / squareFeetPerGallons;
        // FIX 3: Variable name was misspelled (gallonspaintneeded -> gallonsPaintNeeded)
        System.out.println("Paint needed: " + gallonsPaintNeeded + " gallons");
        
        // Now that we are finished, we can close scnnr, even though small application, is best practice
        scnr.close();

    }
}
