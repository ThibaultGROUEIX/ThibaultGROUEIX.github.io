import os
import yaml


map = {
    "SIGGRAPH": "ACM Transactions on Graphics (SIGGRAPH)",
    "SIGGRAPH Asia": "ACM Transactions on Graphics (SIGGRAPH Asia)",
    "TPAMI": "IEEE transactions on pattern analysis and machine intelligence",
    "ECCV Workshop, Learning to Generate 3D Shapes and Scenes": "ECCV Workshop, Learning to Generate 3D Shapes and Scenes",
    "3DV": "International Conference on 3D Vision (3DV)",
    "NeurIPS" : "Conference on Neural Information Processing Systems (NeurIPS)",
    "SGP" : "Eurographics Symposium on Geometry Processing (SGP)",
    "ECCV" : "European Conference on Computer Vision (ECCV)",
    "ICCV" : "International Conference on Computer Vision (ICCV)",
    "CVPR" : "IEEE Conference on Computer Vision and Pattern Recognition (CVPR)",
    "ICLR" : "International Conference on Learning Representations (ICLR)",
    "Eurographics" : "Eurographics",
    "ICCV Workshop, BOP challenge": "ICCV Workshop, BOP challenge",
    "ArXiv": "arXiv preprint arXiv:",
    "TOCHI": "Transactions on Computer-Human Interaction",
    "CGF": "Computer Graphics Forum"
}

# load papers_raw.yaml
with open(os.path.join("_data", "papers_raw.yml"), "r") as f:
    papers = yaml.load(f, Loader=yaml.FullLoader)
# load authors.yaml
with open(os.path.join("_data", "authors.yml"), "r") as f:
    authors = yaml.load(f, Loader=yaml.FullLoader)

paper_id = 0
for paper in papers:
    paper["authors_list"] = []
    # print(paper)
    for idx, author in enumerate(paper["authors"]):
        author_name = ""
        for name in authors[author]["firstname"].split(" "):
            author_name += name[0] + ". "
        author_name += authors[author]["lastname"]
        append_dict = {"name": author_name, "equal": 0}
        if "webpage" in authors[author]:
            author_webpage = authors[author]["webpage"]
            append_dict["webpage"] = author_webpage
        if "equal_contrib" in paper.keys() and (idx + 1) in paper["equal_contrib"]:
            append_dict["equal"] = 1
            print("equal")

        paper["authors_list"].append(append_dict)
    paper["id"] = str(paper_id)
    paper_id += 1
    bibtex = ""
    tag = paper["tag"]
    firstauthor = paper["authors"][0].split(" ")[-1]
    year = paper["year"]
    
    bibtex += "@article{" +f"{tag}_{firstauthor}_{year}" + ",\n "
    bibtex += "author = {"
    for author in paper["authors"]:
        firstname = authors[author]["firstname"]
        lastname = authors[author]["lastname"]
        bibtex += f"{lastname}, {firstname} and "
    bibtex = bibtex[:-5]
    bibtex += "},\n "
    
    bibtex += "title = {" + paper["title"] + "},\n "
    if paper["venue"]  == "ArXiv":
        try:
            bibtex += "journal = {" + map[paper["venue"]] + paper["identifier"] + "},\n "
        except:
            print(paper)
    else:
        bibtex += "journal = {" + map[paper["venue"]]  +  "},\n "
    bibtex += "year = {" + str(paper["year"]) + "},\n "
    bibtex += "}"
    paper["bibtex"] = bibtex

#save to papers.yml
with open(os.path.join("_data", "papers.yml"), "w") as f:
    yaml.dump(papers, f, default_style='"', sort_keys=False)
    
    
    #   bibtex: "@InProceedings{Gao_2023_SIGGRAPH,\n
    #         author = {Gao, William and Aigerman, Noam and Groueix Thibault and Kim, Vladimir and Hanocka, Rana},\n
    #         title = {TextDeformer: Geometry Manipulation using Text Guidance},\n
    #         booktitle = {ACM Transactions on Graphics (SIGGRAPH)},\n
    #         year = {2023},\n
    #       }"