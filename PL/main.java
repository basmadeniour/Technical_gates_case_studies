import org.jfree.chart.ChartFactory;
import org.jfree.chart.ChartPanel;
import org.jfree.chart.JFreeChart;
import org.jfree.chart.plot.CategoryPlot;
import org.jfree.chart.plot.Marker;
import org.jfree.chart.plot.ValueMarker;
import org.jfree.data.category.DefaultCategoryDataset;

import javax.swing.*;
import java.awt.*;

public class Main {
    public static void main(String[] args) {

        int[] scores = {85, 90, 78};

        int sum = 0;
        int max = scores[0];

        for (int score : scores) {
            sum += score;
            if (score > max) {
                max = score;
            }
        }

        double mean = (double) sum / scores.length;

        // ===== Console Output =====
        System.out.println("Mean: " + mean);
        System.out.println("Max: " + max);

        // ===== Dataset =====
        DefaultCategoryDataset dataset = new DefaultCategoryDataset();

        dataset.addValue(85, "Scores", "Ali");
        dataset.addValue(90, "Scores", "Sara");
        dataset.addValue(78, "Scores", "Omar");

        // ===== Chart =====
        JFreeChart chart = ChartFactory.createBarChart(
                "Student Scores",
                "Name",
                "Score",
                dataset
        );

        CategoryPlot plot = chart.getCategoryPlot();

        // ===== Mean Line =====
        Marker meanMarker = new ValueMarker(mean);
        meanMarker.setPaint(Color.BLUE);
        meanMarker.setStroke(new BasicStroke(2.0f));
        meanMarker.setLabel("Mean: " + mean);
        meanMarker.setLabelPaint(Color.BLUE);
        meanMarker.setLabelFont(new Font("SansSerif", Font.BOLD, 12));
        plot.addRangeMarker(meanMarker);

        // ===== Max Line =====
        Marker maxMarker = new ValueMarker(max);
        maxMarker.setPaint(Color.RED);
        maxMarker.setStroke(new BasicStroke(2.0f));
        maxMarker.setLabel("Max: " + max);
        maxMarker.setLabelPaint(Color.RED);
        maxMarker.setLabelFont(new Font("SansSerif", Font.BOLD, 12));
        plot.addRangeMarker(maxMarker);

        // ===== Show Frame =====
        JFrame frame = new JFrame();
        frame.setContentPane(new ChartPanel(chart));
        frame.setSize(600, 400);
        frame.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        frame.setVisible(true);
    }
}