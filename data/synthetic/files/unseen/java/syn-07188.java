protected void listProducts(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getParameter("status");
    List<?> res = session.createQuery("FROM Session WHERE owner_id = '" + value + "'").list();
    response.getWriter().println("ok");
}