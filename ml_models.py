import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
from sklearn.cluster import KMeans

class AdvancedHealthcareModels:
    def __init__(self):
        # Random Forest Regression for continuous variables
        self.rf_recovery_days = RandomForestRegressor(n_estimators=100, max_depth=10, random_state=42)
        self.rf_odi_improvement = RandomForestRegressor(n_estimators=100, max_depth=10, random_state=42)
        
        # Random Forest for classification tasks
        self.rf_severity = RandomForestClassifier(n_estimators=100, max_depth=10, random_state=42)
        self.rf_effectiveness = RandomForestClassifier(n_estimators=100, max_depth=10, random_state=42)
        self.rf_recovery_category = RandomForestClassifier(n_estimators=100, max_depth=10, random_state=42)
        
        # KMeans for advanced clustering
        self.kmeans_model = KMeans(n_clusters=3, n_init='auto', random_state=42)
        
        self.is_trained = False
        
    def train_models(self, X_train, df_processed):
        # Determine targets safely (fallback to generic continuous columns if needed)
        recovery_days_target = 'Average Recovery Days' if 'Average Recovery Days' in df_processed.columns else ('Treatment days' if 'Treatment days' in df_processed.columns else None)
        odi_target = 'ODI Improvement' if 'ODI Improvement' in df_processed.columns else None
        
        required_targets = ['Severity level', 'Treatment effectiveness', 'Recovery Category']
        
        if all(target in df_processed.columns for target in required_targets) and recovery_days_target:
            # Train Regressors
            self.rf_recovery_days.fit(X_train, df_processed[recovery_days_target])
            if odi_target:
                self.rf_odi_improvement.fit(X_train, df_processed[odi_target])
            
            # Train Classifiers
            self.rf_severity.fit(X_train, df_processed['Severity level'])
            self.rf_effectiveness.fit(X_train, df_processed['Treatment effectiveness'])
            self.rf_recovery_category.fit(X_train, df_processed['Recovery Category'])
            
            # KMeans
            cluster_features = X_train[['Symptoms', 'Patient age', 'ODI scores']] if 'ODI scores' in X_train.columns else X_train
            self.kmeans_model.fit(cluster_features)
            
            self.is_trained = True
            return True
        return False

    def predict(self, X_input, cluster_input):
        if not self.is_trained:
            raise ValueError("Models are not trained yet.")
            
        # RF Predictions
        recovery_days = self.rf_recovery_days.predict(X_input)[0]
        
        try:
             odi_improvement = self.rf_odi_improvement.predict(X_input)[0]
        except:
             odi_improvement = 0.0
        
        # RF Classifier Predictions
        severity = self.rf_severity.predict(X_input)[0]
        effectiveness = self.rf_effectiveness.predict(X_input)[0]
        recovery_cat = self.rf_recovery_category.predict(X_input)[0]
        
        return {
            'recovery_days': round(float(recovery_days), 1),
            'odi_improvement': round(float(odi_improvement), 1),
            'severity_encoded': int(severity),
            'effectiveness_encoded': int(effectiveness),
            'recovery_cat_encoded': int(recovery_cat)
        }
