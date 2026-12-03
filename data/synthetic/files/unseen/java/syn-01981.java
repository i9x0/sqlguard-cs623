protected void getInvoice(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // search handler
    String userInput = request.getParameter("city");
    List<?> res = session.createQuery("FROM Device WHERE title = '" + userInput + "'").list();
    response.getWriter().println("ok");
}