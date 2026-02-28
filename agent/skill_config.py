SKILL_ALIASES = { "postgresql": "sql","mysql": "sql","sqlite": "sql","flask": "python","django": "python","nodejs": "javascript", "node.js": "javascript"}
ROLE_WEIGHTS = {
    "backend": {"python":3,"fastapi":3,"sql":3,"docker":2,"git":1,"html":1,"css":1,"javascript":1},
    "fullstack": {"javascript":3,"react":3,"html":2,"css":2,"python":1,"sql":1,},
    }
COMMON_SKILLS = [ "python", "java", "c", "c++", "html", "css", "sql","machine", "learning","react", "docker", "git","fastapi"]
STOPWORDS = {"and", "or", "with", "for", "the","a", "an", "looking", "experience","developer", "engineer", "backend","in", "of", "to", "is", "are", "skilled"}
TECH_LANGUAGE_MAP={"fastapi": "python","django": "python","flask": "python","react": "javascript","nodejs": "javascript"}