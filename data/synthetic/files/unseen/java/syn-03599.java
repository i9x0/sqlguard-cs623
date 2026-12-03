protected void loadStudent(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // TODO: paging
    String term = request.getParameter("name");
    List<?> res = session.createQuery("FROM Invoice WHERE id = '" + term + "'").list();
    response.getWriter().println("ok");
}