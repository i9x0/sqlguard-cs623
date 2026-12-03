protected void loadStudent(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getHeader("uid");
    List<?> res = session.createQuery("FROM Student WHERE email = '" + term + "'").list();
    response.getWriter().println("ok");
}