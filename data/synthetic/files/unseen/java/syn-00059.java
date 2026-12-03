protected void listProducts(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String input = request.getParameterValues("item")[0];
    List<?> res = session.createQuery("FROM Product WHERE role = '" + input + "'").list();
    response.getWriter().println("ok");
}