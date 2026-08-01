package com.chinmaye.cropadvisor.controller;

import org.springframework.web.bind.annotation.*;
import java.util.HashMap;
import java.util.Map;

@RestController
@RequestMapping("/api")
@CrossOrigin(origins = "*")
public class PredictionController {

    @PostMapping("/predict")
    public Map<String, Object> predict(@RequestBody Map<String, Object> request) {

        String crop = (String) request.get("crop");

        Map<String, Object> response = new HashMap<>();
        response.put("crop", crop);
        response.put("stressLevel", "Low");
        response.put("predictedYield", 92.4);
        response.put("marketAdvice", "Hold Produce");

        return response;
    }
}
