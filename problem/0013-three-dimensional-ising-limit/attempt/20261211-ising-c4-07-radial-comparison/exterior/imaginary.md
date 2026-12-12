# 无穷远源的虚平移和精确的型范数

Lacia，ising-07。采用[同一源全部实半径 (1)–(5)](orbit.md)及其上游。仍记 $C_r=Q+r^2 A$，$U_r=C_r^{-1}\Lambda$，$G(r)=\|D U_r\|^2$，$H(r)=\int_0^r2sG(s)ds$。固定一水平轴，$\tau_x=e^{ixP}$ 为该轴正平移，$P$ 自伴，$J$ 为同轴刚体推进，$\tau_x C_r\tau_{-x}=C_r-2xJ+x^2 A$。在复参数公式中 $(\ ,\ )$ 为双线性延拓，$\langle\ ,\ \rangle$ 为第二槽线性的 Hilbert 内积。

## 结论

$e^{aP}U_r$ 对 $|a|<r$ 有定义。置 $L=\sqrt{r^2-a^2}$，
$$
 \boxed{\begin{aligned}
 e^{aP}U_r-U_L&\in\operatorname{Dom}\sqrt{C_L},\\
 \|\sqrt{C_L}(e^{aP}U_r-U_L)\|^2&=H(r)-H(L),\\
 \|e^{aP}U_r\|&\le C/\big(\sqrt{rL}\,g(r)\big).
 \end{aligned}}                                                     \tag{1}
$$
第二行表示两份不在型域的向量之差。还得到一份压缩谱的精确关系。取 $S_L=C_L^{-1/2}J C_L^{-1/2}$ 按型定义，$b_L=C_L^{-1/2}J U_L$，有
$$
          H(\sqrt{L^2+a^2})-H(L)
              =4a^2\big(b_L,(I+4a^2 S_L^2)^{-1}b_L\big)
                  \qquad(L>0,\ a\in\mathbb R).                      \tag{2}
$$

## 复平移

固定 $r,L>0$，先**不**要求二者与虚移量相关。令
$$
   C(z)=C_r-2zJ+z^2 A,\qquad
   F_z=(L^2-r^2-z^2)A U_L+2z J U_L .
$$
在 $|\Im z|<r$，第一式按共同型域解释。其在第二槽取同一向量时的型实部权为 $r^2-(\Im z)^2+|y-(\Re z)e_1|^2$，故在任一参数紧集上一致控制 $B=C_1$ 型。由谱隙，逆算子从二次空间至共同型域有界并全纯，亦可在固定 $\sqrt B$ 的坐标下用有界强制算子的逆直接核实。令
$$
                    W(z)=U_L+C(z)^{-1}F_z .
$$
实轴上由[预解差 (1)](orbit.md)有 $W(x)=\tau_x U_r$，因而 $W(-ia)=e^{aP}U_r$。确实先投到任一有界 $P$ 谱段，实轴上的等式全纯延拓到该条带，再让谱段穷尽即可。

实轴上 $\Lambda(W(x)-U_L)=H(L)-H(r)$。用 $C(x)(W(x)-U_L)=F_x$，把这份 $\Lambda$ 配对改写为 $(W(x),F_x)$。两侧全纯，故
$$
       H(L)-H(r)=(U_L,F_z)+(C(z)^{-1}F_z,F_z)
                                    \qquad(|\Im z|<r).              \tag{3}
$$
未将 $\Lambda$ 直接作用到一般复参数下的型域差。此时令 $z=-ia$，$L^2=r^2-a^2$。得到 $C(z)=C_L+2iaJ$，$F_z=-2ia J U_L$。第一项由反射为零，第二项为 $-4a^2((I+2ia S_L)^{-1}b_L,b_L)$。$S_L$ 是实自伴有界算子，因 $2L|y_1|\le L^2+|y|^2$。取实部得 (2)。又
$$
              \sqrt{C_L}(W(-ia)-U_L)=-2ia (I+2iaS_L)^{-1} b_L ,
$$
其范数平方即为 (2) 右端。最后物理尺度 $L$ 的谱隙给 $\|W(-ia)-U_L\|\le C\sqrt{H(r)/L}$，另有 $\|U_L\|\le C/(L g(L))$。由[实半径 (3)](orbit.md)及 $\alpha>1/2$ 得 (1)。

## 对物理正高度点的一条方程

以下 $r=1$，$a\in(-1,1)$，$U=U_1$，$u_h=P_h\xi(0)$ 为高度 $h>0$ 的磁预测，记
$$
           F(a,h)=\langle u_h,e^{aP}U\rangle,\qquad
           R(a,h)=\langle Q u_h,e^{aP}U\rangle .
$$
两者为实数，由轴反射。则
$$
    \boxed{\quad
          -(1-a^2)\partial_h F+2ah\partial_a F=1-R(a,h),\qquad
            |R(a,h)|\le C(1-a^2)^{-1/4}h g(h) .
           \quad}                                                   \tag{4}
$$
确实在实平移上 $(C(x)u_h,W(x))=\Lambda(u_h)=1$，两侧仍由双线性延拓。在 $x=-ia$ 时，$J u_h=ihP u_h$，且 $u_h$ 为实向量，$J$ 的项即 $2ah\langle P u_h,W(-ia)\rangle$。这给 (4) 第一式。余项由[物理点的二次位置通量](point.md#缩点和短时间)及 (1)。由 $\|P e^{aP}U\|\le C(1-a)^{-5/4}$，在 $1/2<a<1$ 还可用
$$
          |\partial_a R(a,h)|\le C(1-a)^{-5/4} h g(h).              \tag{5}
$$
该动量上盖在正动量用虚移到 $(1+a)/2$ 后的 (1)，负动量直接用 $\|U\|$。
