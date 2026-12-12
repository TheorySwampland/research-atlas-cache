# 任意形状的三次弱损失与谱矩左端连续性

采用[分数幂稿 (1)](fraction.md)、[首根与三次能量 (1)](../limit.md)、[完全单调性](../polar/variation.md#近极值的两个导数)及原引用。先固定任一实际切线的正倍数 $Z$，不需要回返。窗均为非负有界紧支体窗，归一不固定。更换区块或直接截断成可测窗时，用固定盒内的有界密度逼近，二点近对角可积及 Wick 界给整函数和磁荷在零点附近各阶的传递，首根倒数用 Hurwitz。上盖的常数与窗和场单位无关。

## 损失与高阶余项

令 $m(h)=\int h$，$Q=Q_Z$，$b(h)[u]=DQ(h)[u]$，$F(h)$ 为首根倒数。按[磁荷正谱](../coefficient/kernel.md)，用总质量 $m(h)$ 的有限正测度 $\mu_h$，支于 $[0,F(h)^2]$，写
$$
    Q(t h)/t=\int (1+t^2\lambda)^{-1}d\mu_h(\lambda),\qquad
    M_p(h)=\int \lambda^p d\mu_h(\lambda)\quad(p>0).
$$
特别 $A(h)=M_1(h)=-[t^3]Q(t h)$。有 $\mu_{t h}=t(\lambda\mapsto t^2\lambda)_*\mu_h$。记
$$
    L(h)=m(h)-Q(h),\quad
    \eta(\lambda)=\lambda/(1+\lambda),\quad
    R_j(h)=\int\eta(\lambda)^j d\mu_h(\lambda)\quad(j=1,2,\ldots).
$$
$R_1=L$，$R_2=(3L-DL[h])/2$。有如下精确截断。对每个固定充分小的 $\delta>0$，存在 $0\le g\le h$ 使
$$
    \boxed{\qquad
       F(g)^2\le C\delta,\qquad
        m(h-g)\le \frac{2}{\delta^2}R_2(h),\qquad
            A(g)\le L(h)+C R_2(h).
           \qquad}                                                  \tag{1}
$$
最后一个常数可对小 $\delta$ 一致。

对 $u\ge0$ 记 $B(s)=b(\sqrt s h)[u]$，$B(0)=m(u)$。它完全单调，且有正测度 $\rho_{h,u}$ 满足 $B(s)=\int e^{-s v}d\rho_{h,u}(v)$，总质量 $m(u)$。这是[双流删图 (2)](../../20261211-conformal-locality/choice/magnetic/delete.md)的完全单调性经本端变分稿传递，及 Bernstein 定理。对 $R_2$ 求导，
$$
  DR_2(h)[u]=m(u)-B(1)+B'(1)
       =\int [1-(1+v)e^{-v}]\,d\rho_{h,u}(v)\ge0.                  \tag{2}
$$
一般地，
$$
      DR_j(h)[u]=\int
        \left[1-e^{-v}\sum_{l=0}^{j-1}v^l/l!\right]d\rho_{h,u}(v).
                                                                    \tag{3}
$$
为证，固定 $w$，展开
$$
 \frac{Q(\sqrt{1-z}\,w)}{\sqrt{1-z}}
       =\int\frac{1-\eta}{1-z\eta}\,d\mu_w.
$$
从零次起的前 $j$ 个系数和为 $m(w)-R_j(w)$。在 $w=h$ 沿 $u$ 求导，左侧为 $B(1-z)$，故得 (3)。沿非负窗的线段积分给所有 $R_j$ 逐坐标非减。零坐标只须单向导数。若只需 (2) 中的正号，也可直接用 $B$ 的凸性。

## 选取要保留的部分

令 $0\le\ell_h(x)\le1$ 由下式给出，
$$
    \int u\,\ell_h=\int_0^1 [m(u)-b(v h)[u]]\,dv .
$$
因 $0\le b(v h)[u]\le m(u)$，可取有界密度，$L(h)=\int h\ell_h$。由 GHS，$0\le w\le h$ 时 $L(w)\le\int w\ell_h$。对 $v\ge0$，
$$
             1-(1+v)e^{-v}\ge \tfrac12(1-e^{-v})^2 .
$$
从 (2)、$B$ 非增及 Cauchy，得到
$$
                \left(\int u\ell_h\right)^2
                             \le 2m(u)DR_2(h)[u] .
$$
这里的导数是正有界密度，但不能直接用 $R_2(h)$ 代替 $DR_2(h)[h]$。改在 $w h$ 处用 (2) 并沿 $0<w<1$ 积分，得到更直接的式子
$$
          \left(\int u\ell_h\right)^2
               \le 2m(u)\int_0^1 DR_2(w h)[u]\,dw .                \tag{4}
$$
确实在每个 $w$ 对 $m(u)-b(w h)[u]$ 用上式的指数核不等式，最后再对 $w$ 用 Cauchy。取 $u=h\mathbf1_{\{\ell_h>\delta\}}$，$g=h-u$，(4) 右侧至多 $2m(u)R_2(h)$，即得 (1) 的质量界。

任何 $0\ne v\le g$ 都满足 $L(v)\le\delta m(v)$。由谱表示和首根单调，
$$
     A(v)\le (1+F(v)^2)L(v)
              \le\delta(1+F(g)^2)m(v).
$$
按[首根与能量 (1)](../limit.md)，
$F(g)^2\le C_0\sup_{0\ne v\le g} A(v)/m(v)$，故 $C_0\delta\le1/2$ 时 $F(g)^2\le2C_0\delta$。可测 $g$ 时，可直接从[同稿](../limit.md#传到切线含质量退化的子窗)的三点能量传递扩展。也可先取一致有界、共同紧支的光滑窗趋于 $g$，对应的分母退化时，用近对角可积性及其余部分的质量二次上盖，非退化时抽取子窗弱极限即可。最后
$$
    A(g)-L(g)=\int(1+\lambda)\eta(\lambda)^2d\mu_g(\lambda)
               \le (1+F(g)^2)R_2(g)\le C R_2(h),
$$
其中使用 (2)。这完成 (1)。

## 两层比较

对任意两枚实际切线正倍数 $X,Y$，若
$$
         C_*=\sup_{h\ne0} A_Y(h)/A_X(h)<\infty ,
$$
则对所有非负有界紧支窗有
$$
   \boxed{\quad
      L_Y(h)\le C_* L_X(h)+C(1+C_*)R_{2,X}(h).
          \quad}                                                    \tag{5}
$$
取固定小 $\delta$，在 $X$ 层用 (1)。由 $Q_Y$ 非减，
$$
         L_Y(h)\le L_Y(g)+m(h-g)
                  \le A_Y(g)+m(h-g)
                  \le C_* A_X(g)+m(h-g).
$$
代入 (1) 即得 (5)。特别在 $R_{2,X}/L_X$ 小时，(5) 保留三次比较的确切系数。若只知 $L_X$ 很小，$R_{2,X}/L_X$ 不必小。

对 $0<p<1$，把 (5) 中 $h$ 换成 $t h$，按 $t^{-2-2p}dt$ 积分。单谱点计算给
$$
  \int_0^\infty L_Z(t h)t^{-2-2p}dt =c_{2p} M_{p,Z}(h),\qquad
  \int_0^\infty R_{2,Z}(t h)t^{-2-2p}dt
                           =(1-p)c_{2p} M_{p,Z}(h) .
$$
第二式可由 $R_2=(3L-DL[h])/2$ 分部积分。故
$$
    \boxed{\quad
       \sup_h M_{p,Y}(h)/M_{p,X}(h)
                    \le C_*+ C(1+C_*)(1-p).
         \quad}                                                      \tag{6}
$$
下极限用任一固定窗再逼近 $C_*$，所以从左侧趋于一次正谱矩时，所有形状的上确界确实趋于 $C_*$。若需匹配的幂次，先将 $X$ 换成 $\sqrt{C_*}X$，则
$\sup_h M_{p,Y}/M_{p,X}\le C_*^p(1+C'(1-p))$。在[分数幂稿 (5)](fraction.md)的共同回返假设下，这就给 $0\le d_s-d_2\le C(2-s)$ 于 $1\le s<2$。
