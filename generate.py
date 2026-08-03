import sys

from crossword import *
import random as rm
import copy
class CrosswordCreator():

    def __init__(self, crossword):
        """
        Create new CSP crossword generate.
        """
        self.crossword = crossword
        self.domains = {
            var: self.crossword.words.copy() for var in self.crossword.variables

        }

    def letter_grid(self, assignment):
        """
        Return 2D array representing a given assignment.
        """
        letters = [
            [None for _ in range(self.crossword.width)]
            for _ in range(self.crossword.height)
        ]
        for variable, word in assignment.items():
            direction = variable.direction
            for k in range(len(word)):
                i = variable.i + (k if direction == Variable.DOWN else 0)
                j = variable.j + (k if direction == Variable.ACROSS else 0)
                letters[i][j] = word[k]
        return letters

    def print(self, assignment):
        """
        Print crossword assignment to the terminal.
        """
        letters = self.letter_grid(assignment)
        for i in range(self.crossword.height):
            for j in range(self.crossword.width):
                if self.crossword.structure[i][j]:
                    print(letters[i][j] or " ", end="")
                else:
                    print("█", end="")
            print()

    def save(self, assignment, filename):
        """
        Save crossword assignment to an image file.
        """
        from PIL import Image, ImageDraw, ImageFont
        cell_size = 100
        cell_border = 2
        interior_size = cell_size - 2 * cell_border
        letters = self.letter_grid(assignment)

        # Create a blank canvas
        img = Image.new(
            "RGBA",
            (self.crossword.width * cell_size,
             self.crossword.height * cell_size),
            "black"
        )
        font = ImageFont.truetype("assets/fonts/OpenSans-Regular.ttf", 80)
        draw = ImageDraw.Draw(img)

        for i in range(self.crossword.height):
            for j in range(self.crossword.width):

                rect = [
                    (j * cell_size + cell_border,
                     i * cell_size + cell_border),
                    ((j + 1) * cell_size - cell_border,
                     (i + 1) * cell_size - cell_border)
                ]
                if self.crossword.structure[i][j]:
                    draw.rectangle(rect, fill="white")
                    if letters[i][j]:
                        _, _, w, h = draw.textbbox((0, 0), letters[i][j], font=font)
                        draw.text(
                            (rect[0][0] + ((interior_size - w) / 2),
                             rect[0][1] + ((interior_size - h) / 2) - 10),
                            letters[i][j], fill="black", font=font
                        )

        img.save(filename)


    def solve(self):
        """
        Enforce node and arc consistency, and then solve the CSP.
        """
        self.enforce_node_consistency()
        self.ac3()
        return self.backtrack(dict())



    def enforce_node_consistency(self):

        for variable in self.domains :
            len_var = variable.length
            for value in self.domains[variable].copy() :
                if len_var != len(value):
                    self.domains[variable].remove(value)
                else :
                    continue



        """
        Update `self.domains` such that each variable is node-consistent.
        (Remove any values that are inconsistent with a variable's unary
         constraints; in this case, the length of the word.)
        """
        

    def revise(self, x, y):
        status = False
        u = self.crossword.overlaps[x,y]
        if u == None :
            return status
        
        else :
             i,j = self.crossword.overlaps[x,y]
             t = "True"
             f = "Fals"
             status2 = False
             for dx in self.domains[x].copy() :
                 list_status = []
                 counterT =  0
                 counterF = 0

                 for dy in self.domains[y] :
                    if dx[i] != dy[j] :
                        list_status.append(t)
                    else :
                        list_status.append(f)

                 for counter in list_status :
                     if counter == "True" :
                         counterT +=1
                     else :
                         counterF +=1
                 if counterT == len(list_status) :
                     self.domains[x].remove(dx)
                     status2 = True

                 else :
                     continue
        return status2
                     
                                            
        # i,j = self.crossword.overlaps[x,y]
        # valid = False
        # for d1 in self.domains[x].copy():
        #     xi = self.domains[d1][i]

        #     for d2 in self.domains[y].copy():
        #         yi = self.domains[d2][j]

        #         if xi != yi :
        #             self.domains[x].remove(d1)
        #             valid = True
                
        #         else :
        #             continue
        # return valid
        
        # for valuex in self.domains[x].copy() :
            
        #     for valueY in self.domains[y] :
                
        #         if valuex == valueY :
        #             self.domains[x].remove[valuex]



        """
        Make variable `x` arc consistent with variable `y`.
        To do so, remove values from `self.domains[x]` for which there is no
        possible corresponding value for `y` in `self.domains[y]`.

        Return True if a revision was made to the domain of `x`; return
        False if no revision was made.
        """
        raise NotImplementedError


    def ac3(self, arcs=None):
        if arcs is None:
            queue = []
            for variable in self.domains:
                neighbors = self.crossword.neighbors(variable) 
                for ney in neighbors:
                    a = (variable, ney)
                    queue.append(a)
        else:
            queue = list(arcs)
        
        while len(queue) > 0:
            x, y = queue.pop(0)
            status_now = self.revise(x=x, y=y)
            
            if status_now:
                if len(self.domains[x]) == 0:
                    return False
                
               
                neighbors1 = self.crossword.neighbors(x)
                for i in neighbors1:
                    if i != y:
                        append = (i, x) 
                        queue.append(append)
                        
        return True



    # def ac3(self, arcs=None ):
    #     if arcs is None :
    #         queue = []
    #         for variable in self.domains :
    #             neighbors = self.crossword.neighbor(variable)
    #             for ney in neighbors :
    #                 a = (variable,ney)
    #                 queue.append(a)
    #                 # queue = [(x,y),(x,z),..]
        
    #     else :
    #         # for i in arcs :
    #         #     queue.append(i)
    #         queue = list(arcs)
        

    #     while len(queue) > 0 :
            
    #         x,y = queue.pop(0)
    #         status_now = self.revise(x=x,y=y)
    #         if status_now :
    #             if len(self.domains[x]) == 0 :
    #                 return False
            
    #             neighbors1 = self.crossword.neighbors(x)
    #             for i in neighbors1 :
    #                 if i != y :
    #                     append = (i,x)
    #                     queue.append(append)
        
    #     return True

                    

            # while arcs is not None :

            #     for arc in arcs :
            #         x2,y2 = arc
            #         self.revise(x=x2,y=y2)
            #         if len(self.domains[x2]) == 0 :
            #             return False
            #         else :
            #             return True
                        
                    
        # if arcs is None :
        #     queue = []
        #     for variable in self.domains :
        #         _,yel = self.crossword.neighbor(variable)
        #         a = tuple(variable,yel)
        #         queue.append(a)
        #     for _ in queue :
        #          self.revise(a)
        # """
        # Update `self.domains` such that each variable is arc consistent.
        # If `arcs` is None, begin with initial list of all arcs in the problem.
        # Otherwise, use `arcs` as the initial list of arcs to make consistent.

        # Return True if arc consistency is enforced and no domains are empty;
        # return False if one or more domains end up empty.
        # """
        # raise NotImplementedError

    def assignment_complete(self, assignment):


        for var in self.crossword.variables :
            if var not in assignment :
                return False
        return True

        # for sate_now in assignment :
        #     if assignment[sate_now] is None :
        #         return False
            
        # return True

        """
        Return True if `assignment` is complete (i.e., assigns a value to each
        crossword variable); return False otherwise.
        """
        raise NotImplementedError


    def consistent(self, assignment):
        values = list(assignment.values())
        if len(values) != len(set(values)):
            return False
            
        for var in assignment:
            if var.length != len(assignment[var]):
                return False
                
        for var in assignment:
            neighbors = self.crossword.neighbors(var)
            for neighbor in neighbors:
                if neighbor in assignment:
                    i, j = self.crossword.overlaps[var, neighbor]
                    if assignment[var][i] != assignment[neighbor][j]:
                        return False
                        
        return True





    # def consistent(self, assignment):
    #     # first consistence
    #     for var1 in assignment :
    #         for var2 in assignment :
    #             if var1 == var2 :
    #                 continue
    #             elif assignment[var1] == assignment[var2] :
    #                 return False
                
    #     # second consistence
    #     for var in self.crossword.variabels :
    #         if len(assignment[var]) != len(self.crossword[var]) :
    #             return False
            
    #     # thired consistence
    #     for var in assignment :
    #         ney = self.crossword.neighbors(var)
    #         for var_ney in ney :
    #             if var_ney in assignment :
    #                 i,j = self.crossword.overlaps[var,var_ney]
    #                 if assignment[var][i] != assignment[var_ney][j] :
    #                     return False
                

        # consistent_counter = 0
        # for var1 in assignment :
        #     for var2 in assignment :
        #         if var1 == var2 :
        #             continue
        #         elif assignment[var1] == assignment[var2] :
        #             return False

        # consistent_counter += 1
        # # first consistence
        # copy_ass = assignment.copy()
        # for var1 in copy_ass:
        #     newass=copy_ass.remove[var1]
        #     for var2 in newass :
        #         if assignment[var1] != assignment[var2] :
        #             return False        

        """
        Return True if `assignment` is consistent (i.e., words fit in crossword
        puzzle without conflicting characters); return False otherwise.
        """
        raise NotImplementedError

    def order_domain_values(self, var, assignment):
        least = { i:0 for i in self.domains[var]}
        set_neighbors = self.crossword.neighbors(var)
        for d1 in self.domains[var] :
            for ney in set_neighbors :
                if ney not in assignment :
                    i,j = self.crossword.overlaps[var,ney]
                    for d2 in self.domains[ney] :
                        if d1[i] != d2[j] :
                            least[d1]+=1
        least_sorted = sorted(least.keys(),key=lambda word : least[word])
        return least_sorted


        """
        Return a list of values in the domain of `var`, in order by
        the number of values they rule out for neighboring variables.
        The first value in the list, for example, should be the one
        that rules out the fewest values among the neighbors of `var`.
        """
        raise NotImplementedError

    def select_unassigned_variable(self, assignment):
        variables = self.crossword.variables
        dict_MRV = {i:0 for i in variables if i not in assignment}
        dict_Degree = {j:0 for j in variables if j not in assignment}
        for var in variables :
            if var in assignment :
                continue
            else :
            # domain = len(self.domains(var))
                domain = len(self.domains[var])
                degr = len(self.crossword.neighbors(var))
                dict_MRV[var] += domain
                dict_Degree[var] += degr
        
        list_min = []
        min_now = min(dict_MRV.values())
        list_min.append(min_now)
        
        for m in dict_MRV.values() :
            if m == min_now :
                list_min.append(m)
        list_keys = []
        for key0,value in dict_MRV.items() :
            if value == min_now :
                list_keys.append(key0)
                # del dict_MRV[key0]
        
        if len(list_keys) < 2 :
            return list_keys[0]
        
        else :
            
            dic_now = {} #creat a new dict
            for key00 in list_keys :
                a = dict_Degree[key00]
                dic_now[key00] = a
                # dic_now[key00:a]

            list_now = []
            max_degree = max(dic_now,key=dic_now.get)
            for key1111 in dic_now :
                if dic_now[key1111] == dict_Degree[max_degree] :
                    list_now.append(key1111)
                    # del dic_now[max_degree]
            
            if len(list_now) < 2 :
                return list_now[0]
            
            else :
                opop = rm.choice(list_now)
                return opop
            




            # vale_maxi = []
            # for KEY in list_keys:
            #     a = dict_Degree[KEY]
            #     vale_maxi.append(a)
            # max_now= max(vale_maxi)

        # mr_copy = dict_MRV.copy()
        # min_mr = min(mr_copy.values())
        # min_k = None
        # for key,value in mr_copy.items() :
        #     if min_mr == value:
        #         min_k = key
        #         del mr_copy[min_k]
        # min_mr2 = min(mr_copy.values())
        # if min_mr2 != min_mr :
        #     return min_k
        



        # mr2_copy = dict_Degree.copy()
        # max_mr = max(mr2_copy.values())
        # max_k = None
        # for key2,value in mr2_copy.items() :
        #     if max_mr == value:
        #         max_k = key2
        #         del mr2_copy[max_k]
        # max_mr2 = min(mr2_copy.values())
        # if max_mr2 != max_mr :
        #     return max_k
            
        """
        Return an unassigned variable not already part of `assignment`.
        Choose the variable with the minimum number of remaining values
        in its domain. If there is a tie, choose the variable with the highest
        degree. If there is a tie, any of the tied variables are acceptable
        return values.
        """
        raise NotImplementedError


    def backtrack(self, assignment):
        if self.assignment_complete(assignment):
            return assignment

        var = self.select_unassigned_variable(assignment) #select a variable with MRV and DEGREE

        for value in self.order_domain_values(var, assignment):
            assignment[var] = value # add uncertainty var
            
            if self.consistent(assignment):
                domains_backup = copy.deepcopy(self.domains)
                self.domains[var] = {value} #change the value of domain

                arcs = [(neighbor, var) for neighbor in self.crossword.neighbors(var) if neighbor not in assignment]
                
                if self.ac3(arcs):
                    result = self.backtrack(assignment)
                    if result is not None:
                        return result
                
                self.domains = domains_backup
                
            del assignment[var]

        return None




        # complete = self.assignment_complete(assignment=assignment) #c TRUE or FALSE
        # consistent = self.consistent(assignment=assignment) #FALSE or TRUE
        # if complete == True and consistent != False :
        #     return assignment

        # var1 = self.select_unassigned_variable(assignment=assignment)
        # nighbors = self.crossword.neighbors(var)
        # arcs = []
        # for ney in nighbors:
        #     a = (var1,ney)
        #     b = (ney,var1)
        #     arcs.append(a)
        #     arcs.append(b)
        
        # A30t = self.ac3(arcs=arcs)
        # if A30t :
        #     domain1 = self.order_domain_values(assignment=assignment,var=var1)        
        #     for d in domain1 :
        #         assignment[var1] = d
        #         self.backtrack(assignment=assignment)
        # else :
            
              







        # domaims = self.order_domain_values(var=var,assignment=assignment)
        
            
            
                















        # arcs2 = []
        # for var in self.crossword.variables :
        #     if var not in assignment :
        #         neighbors_var = self.crossword.neighbors(var)
        #     else :
        #         continue

        #     for ney in neighbors_var :
        #         n = (var,ney)
        #         arcs2.append(n)
        

        # """
        # Using Backtracking Search, take as input a partial assignment for the
        # crossword and return a complete assignment if possible to do so.

        # `assignment` is a mapping from variables (keys) to words (values).  

        # If no assignment is possible, return None.
        # """
        # raise NotImplementedError


def main():

    # Check usage
    if len(sys.argv) not in [3, 4]:
        sys.exit("Usage: python generate.py structure words [output]")

    # Parse command-line arguments
    structure = sys.argv[1]
    words = sys.argv[2]
    output = sys.argv[3] if len(sys.argv) == 4 else None

    # Generate crossword
    crossword = Crossword(structure, words)
    creator = CrosswordCreator(crossword)
    assignment = creator.solve()

    # Print result
    if assignment is None:
        print("No solution.")
    else:
        creator.print(assignment)
        if output:
            creator.save(assignment, output)


if __name__ == "__main__":
    main()


