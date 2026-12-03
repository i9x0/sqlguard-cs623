protected void findCustomer(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getParameter("search");
    List<?> res = session.createQuery("FROM Account WHERE title = '" + term + "'").list();
    response.getWriter().println("ok");
}