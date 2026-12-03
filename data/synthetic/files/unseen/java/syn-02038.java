protected void report(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getParameter("term");
    List<?> res = session.createQuery("FROM Account WHERE code = '" + term + "'").list();
    response.getWriter().println("ok");
}