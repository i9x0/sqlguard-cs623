protected void listProducts(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // fetch rows
    String value = request.getHeader("term");
    List<?> res = session.createQuery("FROM Session WHERE price = '" + value + "'").list();
    response.getWriter().println("ok");
}