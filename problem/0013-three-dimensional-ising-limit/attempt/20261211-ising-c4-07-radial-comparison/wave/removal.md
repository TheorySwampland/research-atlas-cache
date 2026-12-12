# 二阶读数中的真实长度

使用[精确位置支撑 (1)–(4)](propagation.md)的全部前提及记号，$s<1/2$。将输入的标量函数 $b=b(y,z)$ 记作 $M_b$，乘在 $\eta$ 上，输出的实际横向概率 $p$ 满足
$$
       p(x)=Y,\qquad p(x^2)=Y^2+\kappa .
$$
下文的多项式差写在算子 $T:\eta\mapsto T\eta$ 两侧。例如
$$
  \mathcal P T=(Y^2+\kappa)T-YT M_{y+z}+T M_{yz}.
$$
它代表原端点上的 $\kappa-(Y-y)(z-Y)$。所有这类左、右乘法在以下的共同域交换。

## 结论

令 $T_{\epsilon}:\eta\mapsto E_\epsilon\zeta_\eta$，$E_\epsilon=e^{-\epsilon^2 L}$。对[端点稿](endpoint.md#测试与正则性余量)的 $\psi$，
$$
 \boxed{\begin{aligned}
       \lim_{\epsilon\downarrow0}
            \langle\psi,(\mathcal P^2 L T_\epsilon)\eta\rangle
                    &=-2\langle\psi,\zeta_{(z-y)^2\eta}\rangle ,\\
       \lim_{\epsilon\downarrow0}
            \langle\psi,(\mathcal P^2 J T_\epsilon)\eta\rangle
                    &=0 .
 \end{aligned}}                                                     \tag{1}
$$
第一式另见[距离稿](distance.md#端点测试中使用真正的长度)。第二式与第一式都使用同一枚未经截断的长度，而 $\mathcal P^2$ 作用在 $J,L$ **之后**。以下证明没有把无界 $\kappa$ 两次放进 $J$ 的图。

## 保留原输入标号

设 $T\eta=J^n\chi(r\sqrt L)\zeta_\eta$，$\chi$ 如[精确支撑稿](propagation.md)，$0<r\le1$。也可在 $\chi$ 中并入偶多项式，其原像仍支在 $[-1,1]$。若 $a$ 是固定非负整数，则
$$
          \boxed{\qquad
              \|\mathcal P^a T\|_{2\to 2}
                         \le C_a r^{a-1/2}\|T\|_{2\to 2}.
                   \qquad}                                          \tag{2}
$$
对于 $a=0$ 直接用原算子范数更好。按 $d=y+z$ 和 $e=yz$ 把输入分别分成宽 $r$ 的格，记左端为 $d_j,e_k$，相应正交投影为 $\Pi_{jk}$。在 $T\Pi_{jk}$ 的输出支撑上，有
$$
           |Y|\le C,\qquad
           |Y^2+\kappa-d_jY+e_k|\le C r
$$
由[精确支撑稿末段](propagation.md#横窗细分)得到。这里 $C$ 与 $j,k,r$ 无关。把 $\mathcal P$ 展开成三项，左乘 $Y^2+\kappa-d_jY+e_k$，左乘 $-Y$ 同时右乘 $d-d_j$，右乘 $e-e_k$。各项在该格上都给一个 $C r$ 因子。故
$$
        \|(\mathcal P^a T)\Pi_{jk}\eta\|
                       \le C_a r^a\|T\|_{2\to 2}\|\Pi_{jk}\eta\|_2 .
$$
对固定 $j$，随 $k$ 变动的输出带具有一致有界的重叠度，因它们是同一乘子 $Y^2+\kappa-d_jY$ 的谱带。按平方和求和。其余 $O(r^{-1})$ 枚 $j$ 格用 Cauchy 不等式相加，即得 (2)。

这项论证同时给任意实光滑有界 Lipschitz 剖面 $f$ 的版本。定义
$$
   d_f=(f(z)-f(y))/(z-y),\qquad
   c_f=f(y)-y d_f,\qquad
   \Delta_f T=G_f T-YT M_{d_f}-T M_{c_f}.
$$
按 $d_f,-c_f$ 而非 $d,e$ 分格，左侧使用 $G_f-d_jY+e_k$，有
$$
              \|\Delta_f^a T\|_{2\to2}
                          \le C_{a,f} r^{a-1/2}\|T\|_{2\to2}.
                                                                     \tag{3}
$$
确实 $|f(x)-d_f x-c_f|\le 2\|f'\|_\infty\min\{|x-y|,|x-z|\}$。只需用支撑中的某一对端点给出每格上的界。

## 去掉截断

取实光滑紧支 $f$ 满足 $0\le f(x)\le x^2$，在两横窗所含的大闭区间邻域等于 $x^2$。令 $W=G_{x^2-f}\ge0$，则 $\mathcal P=\Delta_f+W$。对 $x$ 在该邻域外，$x^2$ 至多为 $C\min\{|x-y|,|x-z|\}^2$，常数可取对一切端点统一。因此 $W$ 在 $T$ 的输出支撑上至多为 $Cr^2$。对 $0<r\le1$ 和 $a\ge1$，
$$
     \|(\mathcal P^a-\Delta_f^a)T\|_{2\to2}
                    \le C_a r^{a+1/2}\|T\|_{2\to2}.                  \tag{4}
$$
这是按 $W$ 的各次幂展开并用 (2)。对 $r>1$ 用 $\sqrt{Y^2+\kappa}\le C+r$ 可将右边的幂换成 $C_a(1+r)^{2a}$。

最后把 $e^{-x^2}$ 的 Fourier 原像在 $|t|\le1$ 和 $|t|\asymp2^j$ 上作光滑分割，可写成
$$
             e^{-x^2}=\sum_{j\ge0}\chi_j(2^j x),
$$
每枚偶 $\chi_j$ 的原像支在 $[-1,1]$，任何固定 Schwartz 半范数至多 $C e^{-c4^j}$。可取零号窗支在 $|t|\le1$ 且在 $|t|\le1/2$ 为一，其余窗由相邻放大之差给出。对 $r=2^j\epsilon$ 的第 $j$ 枚，用[精确支撑稿 (2)](propagation.md#结论)得
$$
      \|J\chi_j(r\sqrt L)\zeta_{(\cdot)}\|_{2\to2}
       +\|L\chi_j(r\sqrt L)\zeta_{(\cdot)}\|_{2\to2}
               \le C e^{-c4^j} r^{-2}(1+r^{-s}).
$$
因此固定 $\epsilon>0$ 时可在 $\mathcal P,\Delta_f$ 任意固定次幂后按二次范数相加，左乘无界的各枚幂可各自由闭性识别。取 $a=2$，(4) 给
$$
   \|(\mathcal P^2-\Delta_f^2) J T_\epsilon\|_{2\to2}
       +\|(\mathcal P^2-\Delta_f^2) L T_\epsilon\|_{2\to2}
                      \le C \epsilon^{1/2-s}\qquad(0<\epsilon\le1).
$$
其中 $r>1$ 部分有任意幂小的上盖。因为 $s<1/2$，由[截平稿末式](flat.md#两磁点的二阶测试)即得 (1)。同理，(2) 还表明 $\mathcal P^3 J T_\epsilon$ 及 $\mathcal P^3 L T_\epsilon$ 的普通算子范数趋零，三次作用的结论无需端点稿的测试限制。

**范围。** 该方法对一份 $\mathcal P$ 的误差上盖还不足以去掉截断，也未由 (1) 单独推出内段的迹密度消失。
