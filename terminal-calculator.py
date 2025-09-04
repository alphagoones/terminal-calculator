#!/usr/bin/env python3
"""
Calculatrice utilisant les vraies commandes dialog du terminal
Compatible avec tous les systèmes Linux sans interface graphique
"""

import os
import sys
import subprocess
import tempfile
import re
import math

class TerminalDialogCalculator:
    def __init__(self):
        self.history = []
        self.last_result = 0
        self.settings = {
            'precision': 6,
            'scientific_mode': False,
            'theme': 'classic',
            'show_history_count': 10
        }
        
        # Vérifier si dialog est installé
        if not self.check_dialog():
            print("Installation de dialog...")
            self.install_dialog()
    
    def check_dialog(self):
        """Vérifier si dialog est installé"""
        try:
            subprocess.run(['dialog', '--version'], 
                         stdout=subprocess.DEVNULL, 
                         stderr=subprocess.DEVNULL, 
                         check=True)
            return True
        except (subprocess.CalledProcessError, FileNotFoundError):
            return False
    
    def install_dialog(self):
        """Installer dialog automatiquement"""
        try:
            if os.path.exists('/usr/bin/apt'):
                subprocess.run(['apt', 'update'], check=True, stdout=subprocess.DEVNULL)
                subprocess.run(['apt', 'install', '-y', 'dialog'], check=True)
            elif os.path.exists('/usr/bin/yum'):
                subprocess.run(['yum', 'install', '-y', 'dialog'], check=True)
            elif os.path.exists('/usr/bin/pacman'):
                subprocess.run(['pacman', '-S', '--noconfirm', 'dialog'], check=True)
            else:
                print("Erreur: Impossible d'installer dialog automatiquement.")
                print("Installez dialog manuellement avec votre gestionnaire de paquets.")
                sys.exit(1)
        except subprocess.CalledProcessError:
            print("Erreur lors de l'installation de dialog")
            sys.exit(1)
    
    def run_dialog(self, dialog_type, title, text="", options=None, width=60, height=20):
        """Exécuter une commande dialog et retourner le résultat"""
        cmd = ['dialog', '--title', title]
        
        if dialog_type == 'msgbox':
            cmd.extend(['--msgbox', text, str(height), str(width)])
            try:
                result = subprocess.run(cmd)
                return result.returncode == 0
            except subprocess.CalledProcessError:
                return False
                
        elif dialog_type == 'yesno':
            cmd.extend(['--yesno', text, str(height), str(width)])
            try:
                result = subprocess.run(cmd)
                return result.returncode == 0
            except subprocess.CalledProcessError:
                return False
                
        elif dialog_type == 'inputbox':
            cmd.extend(['--inputbox', text, str(height), str(width)])
            try:
                result = subprocess.run(cmd, stderr=subprocess.PIPE, text=True)
                if result.returncode == 0:
                    return result.stderr.strip()
                else:
                    return None
            except subprocess.CalledProcessError:
                return None
                
        elif dialog_type == 'menu':
            cmd.extend(['--menu', text, str(height), str(width), str(len(options)//2)])
            cmd.extend(options)
            try:
                result = subprocess.run(cmd, stderr=subprocess.PIPE, text=True)
                if result.returncode == 0:
                    return result.stderr.strip()
                else:
                    return None
            except subprocess.CalledProcessError:
                return None
                
        elif dialog_type == 'checklist':
            cmd.extend(['--checklist', text, str(height), str(width), str(len(options)//3)])
            cmd.extend(options)
            try:
                result = subprocess.run(cmd, stderr=subprocess.PIPE, text=True)
                if result.returncode == 0:
                    return result.stderr.strip()
                else:
                    return None
            except subprocess.CalledProcessError:
                return None
                
        elif dialog_type == 'radiolist':
            cmd.extend(['--radiolist', text, str(height), str(width), str(len(options)//3)])
            cmd.extend(options)
            try:
                result = subprocess.run(cmd, stderr=subprocess.PIPE, text=True)
                if result.returncode == 0:
                    return result.stderr.strip()
                else:
                    return None
            except subprocess.CalledProcessError:
                return None
        
        return None
    
    def show_main_menu(self):
        """Afficher le menu principal"""
        while True:
            system_info = f"Système: {os.uname().sysname} {os.uname().release}\\n"
            system_info += f"Python: {sys.version.split()[0]}\\n"
            system_info += f"Dernier résultat: {self.last_result if self.last_result != 0 else 'Aucun'}\\n"
            system_info += f"Mode scientifique: {'Activé' if self.settings['scientific_mode'] else 'Désactivé'}"
            
            menu_text = f"{system_info}\\n\\nChoisissez une option:"
            
            options = [
                "1", "Calculer une expression",
                "2", "Configuration",
                "3", "Historique des calculs", 
                "4", "Aide - Fonctions disponibles",
                "5", "Calcul rapide (mode direct)",
                "6", "Quitter"
            ]
            
            choice = self.run_dialog('menu', 'Calculatrice Terminal - Menu Principal', 
                                   menu_text, options, 70, 20)
            
            if choice == "1":
                self.calculator_dialog()
            elif choice == "2":
                self.configuration_dialog()
            elif choice == "3":
                self.history_dialog()
            elif choice == "4":
                self.help_dialog()
            elif choice == "5":
                self.quick_calc_mode()
            elif choice == "6" or choice is None:
                if self.confirm_exit():
                    break
    
    def calculator_dialog(self):
        """Interface de calculatrice principale"""
        while True:
            prompt = f"Entrez une expression mathématique:\\n\\n"
            prompt += f"Exemples: 2+3*4, sqrt(16), sin(pi/4), ans*2\\n"
            prompt += f"Dernier résultat: {self.last_result}\\n\\n"
            prompt += f"(Utilisez 'ans' pour réutiliser le dernier résultat)"
            
            expression = self.run_dialog('inputbox', 'Calculatrice', prompt, width=70, height=12)
            
            if expression is None:
                break
                
            if expression.strip() == "":
                continue
                
            try:
                result = self.safe_eval(expression)
                formatted_result = self.format_result(result)
                
                result_text = f"Expression: {expression}\\n\\n"
                result_text += f"Résultat: {formatted_result}\\n\\n"
                result_text += f"Continuer les calculs ?"
                
                self.add_to_history(expression, formatted_result)
                self.last_result = result
                
                if not self.run_dialog('yesno', 'Résultat du Calcul', result_text, width=60, height=10):
                    break
                    
            except ValueError as e:
                error_text = f"Erreur de calcul:\\n\\n{str(e)}\\n\\nVeuillez vérifier votre expression."
                self.run_dialog('msgbox', 'Erreur de Calcul', error_text, width=60, height=10)
    
    def quick_calc_mode(self):
        """Mode calcul rapide - plusieurs calculs successifs"""
        self.run_dialog('msgbox', 'Mode Calcul Rapide', 
                       'Mode calcul rapide activé.\\n\\n' +
                       'Vous pouvez effectuer plusieurs calculs successifs.\\n' +
                       'Laissez vide ou annulez pour revenir au menu.', 
                       width=60, height=10)
        
        while True:
            prompt = f"Calcul rapide (Dernier: {self.last_result}):"
            expression = self.run_dialog('inputbox', 'Calcul Rapide', prompt, width=50, height=8)
            
            if expression is None or expression.strip() == "":
                break
                
            try:
                result = self.safe_eval(expression)
                formatted_result = self.format_result(result)
                
                self.add_to_history(expression, formatted_result)
                self.last_result = result
                
                # Affichage rapide du résultat
                result_text = f"{expression} = {formatted_result}"
                self.run_dialog('msgbox', 'Résultat', result_text, width=50, height=6)
                
            except ValueError as e:
                self.run_dialog('msgbox', 'Erreur', str(e), width=50, height=8)
    
    def configuration_dialog(self):
        """Configuration de la calculatrice"""
        while True:
            config_text = "Configuration actuelle:\\n\\n"
            config_text += f"• Précision: {self.settings['precision']} décimales\\n"
            config_text += f"• Mode scientifique: {'Activé' if self.settings['scientific_mode'] else 'Désactivé'}\\n"
            config_text += f"• Historique: {self.settings['show_history_count']} entrées\\n\\n"
            config_text += "Que voulez-vous configurer ?"
            
            options = [
                "1", "Précision des résultats",
                "2", "Mode scientifique",
                "3", "Taille de l'historique",
                "4", "Retour au menu principal"
            ]
            
            choice = self.run_dialog('menu', 'Configuration', config_text, options, 70, 15)
            
            if choice == "1":
                self.config_precision()
            elif choice == "2":
                self.config_scientific_mode()
            elif choice == "3":
                self.config_history_size()
            elif choice == "4" or choice is None:
                break
    
    def config_precision(self):
        """Configurer la précision"""
        precision_text = f"Précision actuelle: {self.settings['precision']} décimales\\n\\n"
        precision_text += "Entrez le nombre de décimales (0-15):"
        
        precision = self.run_dialog('inputbox', 'Configuration Précision', 
                                  precision_text, width=50, height=10)
        
        if precision is not None:
            try:
                prec = int(precision)
                if 0 <= prec <= 15:
                    self.settings['precision'] = prec
                    self.run_dialog('msgbox', 'Configuration', 
                                  f'Précision définie à {prec} décimales', 
                                  width=40, height=6)
                else:
                    self.run_dialog('msgbox', 'Erreur', 
                                  'La précision doit être entre 0 et 15', 
                                  width=40, height=6)
            except ValueError:
                self.run_dialog('msgbox', 'Erreur', 
                              'Veuillez entrer un nombre valide', 
                              width=40, height=6)
    
    def config_scientific_mode(self):
        """Configurer le mode scientifique"""
        mode_text = "Le mode scientifique active les fonctions avancées:\\n\\n"
        mode_text += "• Fonctions trigonométriques (sin, cos, tan)\\n"
        mode_text += "• Logarithmes et exponentielles\\n"
        mode_text += "• Constantes mathématiques (pi, e)\\n\\n"
        mode_text += f"Mode actuel: {'Activé' if self.settings['scientific_mode'] else 'Désactivé'}\\n\\n"
        mode_text += "Activer le mode scientifique ?"
        
        result = self.run_dialog('yesno', 'Mode Scientifique', mode_text, width=60, height=15)
        self.settings['scientific_mode'] = result
        
        status = "activé" if result else "désactivé"
        self.run_dialog('msgbox', 'Configuration', 
                       f'Mode scientifique {status}', width=40, height=6)
    
    def config_history_size(self):
        """Configurer la taille de l'historique"""
        history_text = f"Taille actuelle de l'historique: {self.settings['show_history_count']}\\n\\n"
        history_text += "Entrez le nombre d'entrées à conserver (5-100):"
        
        size = self.run_dialog('inputbox', 'Taille Historique', 
                             history_text, width=50, height=10)
        
        if size is not None:
            try:
                size_int = int(size)
                if 5 <= size_int <= 100:
                    self.settings['show_history_count'] = size_int
                    # Ajuster l'historique existant si nécessaire
                    if len(self.history) > size_int:
                        self.history = self.history[-size_int:]
                    self.run_dialog('msgbox', 'Configuration', 
                                  f'Taille de l\'historique définie à {size_int}', 
                                  width=40, height=6)
                else:
                    self.run_dialog('msgbox', 'Erreur', 
                                  'La taille doit être entre 5 et 100', 
                                  width=40, height=6)
            except ValueError:
                self.run_dialog('msgbox', 'Erreur', 
                              'Veuillez entrer un nombre valide', 
                              width=40, height=6)
    
    def history_dialog(self):
        """Afficher l'historique"""
        if not self.history:
            self.run_dialog('msgbox', 'Historique', 
                           'Aucun calcul dans l\'historique.\\n\\n' +
                           'Effectuez quelques calculs pour voir l\'historique ici.',
                           width=50, height=8)
            return
        
        # Préparer la liste de l'historique pour l'affichage
        history_text = "Historique des calculs:\\n\\n"
        recent_history = self.history[-self.settings['show_history_count']:]
        
        for i, calc in enumerate(recent_history, 1):
            history_text += f"{i:2d}. {calc}\\n"
        
        history_text += f"\\nTotal: {len(self.history)} calculs"
        
        options = [
            "1", "Fermer",
            "2", "Effacer l'historique"
        ]
        
        choice = self.run_dialog('menu', 'Historique des Calculs', 
                               history_text, options, 80, 20)
        
        if choice == "2":
            if self.run_dialog('yesno', 'Confirmer', 
                             'Voulez-vous vraiment effacer tout l\'historique ?\\n\\n' +
                             'Cette action est irréversible.', 
                             width=50, height=8):
                self.history.clear()
                self.last_result = 0
                self.run_dialog('msgbox', 'Historique', 
                               'Historique effacé avec succès.', 
                               width=40, height=6)
    
    def help_dialog(self):
        """Afficher l'aide"""
        while True:
            help_text = "Documentation de la calculatrice\\n\\n"
            help_text += "Choisissez une section d'aide:"
            
            options = [
                "1", "Opérateurs arithmétiques",
                "2", "Fonctions mathématiques", 
                "3", "Constantes et variables",
                "4", "Exemples d'utilisation",
                "5", "Retour au menu principal"
            ]
            
            choice = self.run_dialog('menu', 'Aide - Calculatrice', 
                                   help_text, options, 60, 15)
            
            if choice == "1":
                self.show_operators_help()
            elif choice == "2":
                self.show_functions_help()
            elif choice == "3":
                self.show_constants_help()
            elif choice == "4":
                self.show_examples_help()
            elif choice == "5" or choice is None:
                break
    
    def show_operators_help(self):
        """Aide sur les opérateurs"""
        operators_text = "OPÉRATEURS ARITHMÉTIQUES\\n\\n"
        operators_text += "+     Addition                (ex: 5+3 = 8)\\n"
        operators_text += "-     Soustraction            (ex: 10-4 = 6)\\n"
        operators_text += "*     Multiplication          (ex: 6*7 = 42)\\n"
        operators_text += "/     Division                (ex: 15/3 = 5)\\n"
        operators_text += "**    Puissance               (ex: 2**3 = 8)\\n"
        operators_text += "%     Modulo (reste)          (ex: 10%3 = 1)\\n"
        operators_text += "()    Parenthèses            (ex: (2+3)*4 = 20)\\n\\n"
        operators_text += "Les opérations suivent l'ordre de priorité mathématique:\\n"
        operators_text += "1. Parenthèses\\n2. Puissances\\n3. *, /, %\\n4. +, -"
        
        self.run_dialog('msgbox', 'Aide - Opérateurs', operators_text, width=65, height=18)
    
    def show_functions_help(self):
        """Aide sur les fonctions"""
        functions_text = "FONCTIONS MATHÉMATIQUES\\n\\n"
        functions_text += "Fonctions de base:\\n"
        functions_text += "sqrt(x)    Racine carrée         (ex: sqrt(16) = 4)\\n"
        functions_text += "abs(x)     Valeur absolue        (ex: abs(-5) = 5)\\n"
        functions_text += "round(x)   Arrondi               (ex: round(3.7) = 4)\\n"
        functions_text += "min(a,b)   Minimum               (ex: min(5,3) = 3)\\n"
        functions_text += "max(a,b)   Maximum               (ex: max(5,3) = 5)\\n\\n"
        
        if self.settings['scientific_mode']:
            functions_text += "Fonctions scientifiques (mode activé):\\n"
            functions_text += "sin(x)     Sinus                 (ex: sin(pi/2) = 1)\\n"
            functions_text += "cos(x)     Cosinus               (ex: cos(0) = 1)\\n"
            functions_text += "tan(x)     Tangente              (ex: tan(pi/4) ≈ 1)\\n"
            functions_text += "log(x)     Logarithme naturel    (ex: log(e) = 1)\\n"
            functions_text += "exp(x)     Exponentielle         (ex: exp(1) ≈ 2.718)\\n"
        else:
            functions_text += "Fonctions scientifiques disponibles en mode scientifique\\n"
            functions_text += "(Activez le mode scientifique dans la configuration)"
        
        self.run_dialog('msgbox', 'Aide - Fonctions', functions_text, width=65, height=20)
    
    def show_constants_help(self):
        """Aide sur les constantes"""
        constants_text = "CONSTANTES ET VARIABLES\\n\\n"
        constants_text += "Constantes mathématiques:\\n"
        constants_text += "pi         Pi ≈ 3.14159          (ex: 2*pi ≈ 6.283)\\n"
        constants_text += "e          Nombre d'Euler ≈ 2.718 (ex: e**2 ≈ 7.389)\\n\\n"
        constants_text += "Variables spéciales:\\n"
        constants_text += f"ans        Dernier résultat = {self.last_result}\\n"
        constants_text += "           (ex: ans*2, ans+10)\\n\\n"
        constants_text += "Note: La variable 'ans' est automatiquement mise à jour\\n"
        constants_text += "après chaque calcul réussi."
        
        self.run_dialog('msgbox', 'Aide - Constantes', constants_text, width=60, height=15)
    
    def show_examples_help(self):
        """Aide avec exemples"""
        examples_text = "EXEMPLES D'UTILISATION\\n\\n"
        examples_text += "Calculs simples:\\n"
        examples_text += "2+3*4          = 14\\n"
        examples_text += "(2+3)*4        = 20\\n"
        examples_text += "2**3           = 8\\n"
        examples_text += "15/3           = 5\\n\\n"
        examples_text += "Avec fonctions:\\n"
        examples_text += "sqrt(16)+3     = 7\\n"
        examples_text += "abs(-10)*2     = 20\\n"
        examples_text += "round(3.7)     = 4\\n\\n"
        examples_text += "Avec constantes:\\n"
        examples_text += "2*pi           ≈ 6.283\\n"
        examples_text += "e**2           ≈ 7.389\\n"
        examples_text += "ans*1.5        (utilise le dernier résultat)\\n\\n"
        examples_text += "Expressions complexes:\\n"
        examples_text += "sqrt(abs(-16)) + 2*pi/4"
        
        self.run_dialog('msgbox', 'Aide - Exemples', examples_text, width=65, height=20)
    
    def confirm_exit(self):
        """Confirmer la sortie"""
        return self.run_dialog('yesno', 'Quitter', 
                              'Voulez-vous vraiment quitter la calculatrice ?\\n\\n' +
                              f'Historique: {len(self.history)} calculs sauvegardés',
                              width=50, height=8)
    
    def safe_eval(self, expression):
        """Évaluation sécurisée des expressions mathématiques"""
        # Remplacer ans par le dernier résultat
        expression = expression.replace('ans', str(self.last_result))
        
        # Fonctions de base toujours disponibles
        allowed_names = {
            "abs": abs, "round": round, "min": min, "max": max,
            "sqrt": math.sqrt, "pi": math.pi, "e": math.e
        }
        
        # Ajouter les fonctions scientifiques si le mode est activé
        if self.settings['scientific_mode']:
            allowed_names.update({
                "sin": math.sin, "cos": math.cos, "tan": math.tan,
                "log": math.log, "exp": math.exp,
                "asin": math.asin, "acos": math.acos, "atan": math.atan,
                "sinh": math.sinh, "cosh": math.cosh, "tanh": math.tanh,
                "log10": math.log10, "ceil": math.ceil, "floor": math.floor
            })
        
        # Vérifications de sécurité
        if not re.match(r'^[0-9+\-*/(). _a-zA-Z]*$', expression):
            raise ValueError("Caractères non autorisés dans l'expression")
        
        # Mots interdits pour la sécurité
        forbidden = ['import', 'exec', 'eval', 'open', 'file', '__', 'input', 'print']
        for word in forbidden:
            if word in expression.lower():
                raise ValueError("Expression non autorisée pour des raisons de sécurité")
        
        try:
            # Évaluation avec contexte limité
            result = eval(expression, {"__builtins__": {}}, allowed_names)
            return float(result)
        except ZeroDivisionError:
            raise ValueError("Division par zéro")
        except OverflowError:
            raise ValueError("Résultat trop grand")
        except ValueError as ve:
            if "math domain error" in str(ve):
                raise ValueError("Erreur de domaine mathématique (ex: sqrt nombre négatif)")
            else:
                raise ValueError(f"Erreur de calcul: {ve}")
        except Exception as e:
            raise ValueError(f"Erreur dans l'expression: {e}")
    
    def format_result(self, result):
        """Formater le résultat selon la précision configurée"""
        if abs(result) > 1e15:
            # Notation scientifique pour les très grands nombres
            return f"{result:.{self.settings['precision']}e}"
        elif result == int(result):
            return str(int(result))
        else:
            precision = self.settings['precision']
            formatted = f"{result:.{precision}f}".rstrip('0').rstrip('.')
            return formatted if '.' in formatted else str(int(float(formatted)))
    
    def add_to_history(self, expression, result):
        """Ajouter un calcul à l'historique"""
        entry = f"{expression} = {result}"
        self.history.append(entry)
        
        # Limiter la taille de l'historique
        max_history = max(self.settings['show_history_count'], 50)  # Minimum 50
        if len(self.history) > max_history:
            self.history = self.history[-max_history:]
    
    def run(self):
        """Lancer la calculatrice"""
        try:
            # Message de bienvenue
            welcome_text = "Bienvenue dans la Calculatrice Terminal !\\n\\n"
            welcome_text += f"Système: {os.uname().sysname} {os.uname().release}\\n"
            welcome_text += f"Python: {sys.version.split()[0]}\\n\\n"
            welcome_text += "Appuyez sur OK pour commencer."
            
            self.run_dialog('msgbox', 'Calculatrice Terminal', welcome_text, width=50, height=10)
            
            # Lancer le menu principal
            self.show_main_menu()
            
            # Effacer l'écran avant de quitter
            os.system('clear')
            
            # Message de sortie
            if len(self.history) > 0:
                print(f"Calculatrice fermée - {len(self.history)} calculs effectués cette session.")
                print(f"Dernier résultat: {self.last_result}")
            else:
                print("Calculatrice fermée - Aucun calcul effectué.")
            
        except KeyboardInterrupt:
            os.system('clear')
            print("Calculatrice fermée par l'utilisateur.")
        except Exception as e:
            os.system('clear')
            print(f"Erreur: {e}")

def main():
    """Fonction principale"""
    # Vérifier si on est root pour l'installation automatique de dialog
    if os.geteuid() != 0:
        print("Note: Lancez avec sudo pour l'installation automatique de dialog si nécessaire.")
    
    calculator = TerminalDialogCalculator()
    calculator.run()

if __name__ == "__main__":
    main()
