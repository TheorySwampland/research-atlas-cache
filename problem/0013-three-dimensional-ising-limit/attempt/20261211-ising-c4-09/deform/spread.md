# 弥散磁窗下的分数谱矩最佳比

采用[弥散正实源 (1)](diffuse.md)、[逐点势 (1)](potential.md)、[分数幂 (1)](fraction.md)和主端[倒根平方平移 (1)–(2)](../cascade.md)。沿用弥散稿的 $g,h,b_*$，写 $m(h)=\int h$。设二点双向可比，记
$$
       \rho=\sup_h\sqrt{A_Y(h)/A_X(h)},\qquad
       r_p(h)=\big(M_{p,X}(h)/m(h)\big)^{1/(2p)}.
$$
这次 $Y$ 为比较式的分子，对应弥散正实源稿中将 $X,Y$ 对换。$M_p$ 是磁荷谱的 $p$ 次矩，$A=M_1$。全部非零非负有界紧支体窗都可用。

## 结论

对每个固定 $0<p<1$，
$$
  \boxed{\quad
      \lim_{\delta\downarrow0}\ \sup_{b_*(h)\le\delta r_p(h)}
           \left(\frac{M_{p,Y}(h)}{M_{p,X}(h)}\right)^{1/(2p)}
                         \ \le\ \rho .
      \quad}                                                        \tag{1}
$$
只要 $\rho$ 可由同一套共同短距极限的模板逼近，(1) 就是等号，特别包含[共同短距回返](bound.md)。这里用 $r_p$ 定标，未将它替换成可能大很多的首根倒数。

另一个范围是概率窗 $h_j$，允许选共同的正单位倍数 $d_j$ 满足
$$
    d_j b_*(h_j)\to0,\qquad
    \sup_j d_j^2 A_X(h_j)<\infty,\qquad
    \sup_j Q_X^\infty(h_j)/d_j<\infty .                                \tag{2}
$$
则对[磁荷对数与积分稿](bound.md)的读数及任意固定 $n>r>0$，
$$
 \boxed{\begin{aligned}
    \limsup_j (E_Y(h_j)-E_X(h_j))&\le \log\rho,\\
    \limsup_j \left(H_{n,r,X}(h_j)/H_{n,r,Y}(h_j)\right)^{1/(n-r)}
                                      &\le\rho .
 \end{aligned}}                                                     \tag{3}
$$
此处 $E_Z$ 用磁荷的线性项减正源读数，$H_{n,r}$ 用磁荷自身的幂。弥散区域的这些比较并没有排除任一具体模板在不同实际格距下给出不同的读数。

## 正谱矩上盖

先以 $\rho X$ 替代 $X$，使得 $A_Y\le A_X$，即 $\rho=1$。$b_*$ 若因选用的共同 $g$ 改变，只改变固定常数。由[实源稿 (1)](diffuse.md)取 $\kappa=0$，有
$$
        L_Y(v)\le L_X(v)+\omega(b_*(v)) A_X(v),\qquad
                        L_Z(v)=m(v)-Q_Z(v),                        \tag{4}
$$
$\omega$ 可取非减且在零处趋零。给 $t>0$ 和 $B\ge1$，置 $v_t=h\mathbf1_{\{t^2P_h\le B\}}$，这里 $P_h$ 用 $X$ 的二点单位。取固定小 $d>0$，则 $0<t\le d/b_*(h)$ 时，
$$
     L_Y(t h)-L_X(t h)
         \le \omega(d)t^3 A_X(v_t)+t\,m(h-v_t).
$$
这是因 $L_X$ 保序，$Q_Y$ 保序。未限制 $h$ 的逐点总势。对右侧按 $t^{-2-2p}dt$ 积分，第一项用 $A_X(v_t)\le C\int v_t P_h$，得到
$$
       C_p[\omega(d)B^{1-p}+B^{-p}]\int h P_h^p.
$$
确实对每个 $x$ 在 $t=\sqrt{B/P_h(x)}$ 处分段。余下的大剂量段用 $L_Y(t h)\le t m(h)$，费用至多 $C_p m(h)(b_*/d)^{2p}$。由逐点势和[谱积分 (1)](fraction.md)，
$$
        M_{p,Y}(h)/M_{p,X}(h)-1
              \le C_p\left[
                 \omega(d)B^{1-p}+B^{-p}
                    +\left(\frac{b_*}{d r_p(h)}\right)^{2p}\right].
$$
先取 $B$ 大，再取 $d$ 小，最后送 $b_*/r_p$ 至零，证得 (1)。

## 两种剩余读数

仍取 $\rho=1$。每项先把两场同乘 $d_j$，这不改变 (3) 中的差与比。以下暂用 $X,Y$ 表示已取该单位的两场。(4) 的常数仅需二点比，并不依赖共同单位。在 (2) 的假设下，两层的三次项和饱和荷均有一致上盖，后者由[非负源比较 (1)](../../20261211-tangent-uniqueness/defect/order.md)给出。按 (4)，对每个固定的 $t$ 有
$$
     \big[Q_X(t h_j)-Q_Y(t h_j)\big]_+\longrightarrow0 .
$$
近零两份磁荷都是 $t+O(t^3)$，无穷远都有界。因此
$$
    \limsup_j(E_Y(h_j)-E_X(h_j))\le0,\qquad
    \limsup_j H_{n,r,X}(h_j)/H_{n,r,Y}(h_j)\le1 .
$$
第二个分母只须在充分小的固定剂量区间积分就有统一正下盖。恢复单位时，$E_{\rho X}=E_X+\log\rho$，$H_{n,r,\rho X}=\rho^{r-n}H_{n,r,X}$，所以得到的正是
$$
     \limsup_j(E_Y(h_j)-E_X(h_j))\le\log\rho,\qquad
     \limsup_j (H_{n,r,X}(h_j)/H_{n,r,Y}(h_j))^{1/(n-r)}\le\rho .
$$

## 下盖

取一个共同短距极限 $(U,V)$ 和正概率模板 $p_0$，在其支撑立方内部处处正。在固定宏观概率窗 $h_0$ 上以参数 $L$ 作主端平方平移，再令 $L\to\infty$。各层按 01 端[弥散稿 (12)](../../20261211-c4-01-dilation-order/terminal/diffuse.md)的证明可保证，在每个固定 $L$ 的阵列极限中 $b_*$ 的上极限不超过 $b_*(h_0)$。先取阵列极限再令 $L$ 增大，实际输入剂量改为 $t/\sqrt L$，输出磁荷乘 $\sqrt L$。所得曲线逐点趋于
$$
          t\longmapsto
           \frac{t}{\sqrt{1+2A_U(p_0)t^2}},\qquad
           \frac{t}{\sqrt{1+2A_V(p_0)t^2}} .
$$
此处 $U,V$ 分别对应 $X,Y$。主端稿 (2) 给相同方式归一后的两份饱和荷共同上盖。两份归一三次项也有界，由平方平移的首根倒数上盖即可。于是可在共同对角列上传到所有固定的 $M_p$、$E$ 和 $H_{n,r}$ 读数，$0<p<1$ 的 $M_p$ 只需大剂量处以一上盖 $1-Q(t h)/t$。原概率窗的 $r_p$ 可比于 $\sqrt L$。故 $b_*/r_p\to0$，(1) 左边至少为 $\sqrt{A_V(p_0)/A_U(p_0)}$。在固定立方内加任意小的正隆起，再按积分归一，可逼近任意给定模板的三次比。

在 (2) 中取 $d_j=1/\sqrt L$，刚才的同一列满足三个条件，且由两份极限曲线换元，(3) 左边依次趋于 $\tfrac12\log(A_V(p_0)/A_U(p_0))$ 和 $\sqrt{A_V(p_0)/A_U(p_0)}$。所以只要共同短距极限模板可逼近 $\rho$，(3) 也不能再降低常数。
