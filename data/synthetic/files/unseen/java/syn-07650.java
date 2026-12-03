protected void findCustomer(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getParameterValues("uid")[0];
    List<?> res = session.createQuery("FROM Log WHERE score = '" + term + "'").list();
    response.getWriter().println("ok");
}