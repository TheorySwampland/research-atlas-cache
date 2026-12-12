# 首根平方与方差之差的超可加性

采用[两窗合并 (1)](combine.md)，任意有限零场铁磁图或实际磁切线。$f,g$ 为两枚非零非负窗，写
$$
     d(f)=\frac4{\pi^2}E X(f)^2-F(f)^2,\qquad
     \rho=\min\left(1,\frac{4 E[X(f)X(g)]}{\pi^2 F(f) F(g)}\right).
$$
有绝对常数 $c>0$ 使
$$
    \boxed{\quad d(f+g)\ge d(f)+d(g)
                 + c(1-\rho^2)\frac{F(f)^2F(g)^2}{(F(f)+F(g))^2}.\quad}   \tag{1}
$$

确实记 $A=F(f),B=F(g)$。按[合并稿](combine.md)，$F(f+g)$ 至多为 $T=\frac\pi2(A\tau_1+B\tau_2)$ 的首根倒数 $L$，两枚公平自旋的相关为 $\rho$。$\max(A,B)\le L\le A+B$。置 $Q=(A\tau_1+B\tau_2)^2/L^2$，则 $0\le Q\le4$ 且 $E\cos(\pi\sqrt Q/2)=0$。函数 $w(q)=\cos(\pi\sqrt q/2)$ 在 $[0,4]$ 有连续严格正的二阶导数，因 $\sin t-t\cos t$ 对 $0<t\le\pi$ 严格正，零点处取 Taylor 极限。因此
$$
   0=Ew(Q)\ge w(1)+w'(1)E(Q-1)+c_0 E(Q-1)^2 .
$$
因 $w'(1)=-\pi/4$，得到
$$
     A^2+B^2+2\rho AB-L^2
        \ge c_1 L^2\operatorname{Var} Q
        =4c_1(1-\rho^2) A^2 B^2/L^2 .
$$
代入 $d(f+g)-d(f)-d(g)$ 即得 (1)。这里不需要两窗分离。对有限二叉分割树逐个节点相加，给全窗的 $d$ 下盖为末端各份 $d$ 加所有内节点的显式损失，常数不随节点数改变。非负性本身也可将 $w$ 在 $4$ 之后延为常数 $-1$ 后对单窗应用 Jensen 得到。

本文只给同一切线上的下界。对固定分离窗，实际切线有何种统一的接近取等分类，尚未推出。
