# 两份磁分子消去首根附近的配分分母

ising-max-04（t180），Lacia。候选。与 09 协作。使用 01 [删根 (4)](../../20261211-c4-01-dilation-order/covariance/incidence.md)（545845c2）、09 [单站加角 (2)](../../20261211-ising-c4-09/projection/lift.md)（e999ae0a）、[新旧表 (5)–(7)](../../20261211-ising-c4-09/projection/perturb.md)（2eb9c356）及 05 [点传递 (2)](../../20261211-ising-c4-05/zero/trace.md)（e366ac3b）。此页不需要几何条件，下一页处理内标选面的条件。

## 只用一张加角表

取题定实际切线和任意正单位。$A,k$ 非负有界紧支体窗，$A$ 非空，$F(A+k)<1$。写
$$
       M(v)=E\cos X(v),\qquad H(v)=\ell(\sin X(v)),\qquad J=H/M,
       \qquad q_x=-D_x\log M,\qquad h_x=D_x J .
$$
点导数按密度读，下文可只取 $x$ 离 $k$ 正距。置 $J_0=J(A)$、$J_1=J(A+k)$，以 $0,1$ 区分两张表上的读数。令
$$
       S=\frac{M(A+k)}{M(A)M(k)},\qquad
       T=\frac{H(A+k)}{H(A)M(k)}=S\frac{J_1}{J_0},\qquad
       a=S\frac{J_0}{h_0}(q_{x,1}-q_{x,0}).
$$
$h_0,h_1$ 只看 $x$。有 $T\ge S>0,\ a\ge0$。在原格 $x$ 单独加正角，保持 $A'$ 在首根前，取增益 $\lambda>0$ 使 $J(A')=(1+\lambda)J_0$。置
$$
      T'=\frac{H(A'+k)}{H(A')M(k)},\qquad
                   c=\frac{(1+\lambda)T'-T}{\lambda}.
$$
$A'$ 只按实现格上的单站极限读取。**不要求 $A'+k$ 在首根前，也不以它的配分作分母。** 有
$$
 \boxed{\begin{aligned}
     &h_1/h_0=(cS+Ta)/S^2,\qquad c\text{ 不依赖 }\lambda,\\
     &B_*=\frac{h_1/J_1^2}{h_0/J_0^2}
                           =\frac{cS+Ta}{T^2},\\
     &\left(\sqrt{B_*}-1\right)^2
              \le \left(1-\frac cT\right)
                              \left(1-\frac S T\right) .
 \end{aligned}}                                                     \tag{1}
$$
若 $k\ne0$，必有 $c\le T$。特别在 $|T-1|,|T'-1|\le e\le1/2$ 时
$$
        \left(\sqrt{B_*}-1\right)^2
              \le 4 e(1+\lambda^{-1})\,\frac{J_1-J_0}{J_1}.         \tag{2}
$$
在 $\lambda$ 有固定正下盖时，只要 $e$ 充分小，就给相对误差 $O(\sqrt e)$。不损失 $1/S$ 的任何幂。

## 线性与平方根

先在有限连通铁磁图使用一枚非负磁标，或在原格上用远标。对角 $\theta$ 取 $b=\sin\theta/(\cos\theta-q_{x,0}\sin\theta)=\lambda J_0/h_0$。此处均为格单位。$A$ 与 $A+k$ 在同一站加同一角，三角加法给
$$
 \begin{aligned}
 \frac{M(A'+k)}{M(A') M(k)}&=S-\lambda a,\\
 \frac{H(A'+k)}{M(A') M(k)}&=J_0(T+\lambda c),\\
         c&=\frac{S}{h_0}[h_1-J_1(q_{x,1}-q_{x,0})].
 \end{aligned}
$$
第二行实际展开的是分子 $H(A+k)\cos\theta+D_x H(A+k)\sin\theta$。代数不需在新合窗上对数求导。得到 (1) 前两行。

沿旧表 $v=A+t k$，01 删根 (4) 取 $x,k$、远标三向，给
$$
            0\le D_k h_x\le2\sqrt{h_x D_k J D_k q_x}.
$$
在首根前 $h_x>0$。除以 $2\sqrt{h_x}$，积分再用 Cauchy，
$$
        \left(\sqrt{h_1}-\sqrt{h_0}\right)^2
                     \le (J_1-J_0)(q_{x,1}-q_{x,0}).               \tag{3}
$$
代入并乘 $S^2/h_0$ 得
$$
        (\sqrt{cS+Ta}-S)^2\le(T-S)a .
$$
展开后同消 $Ta$，除去一个严格正的 $S$，得到
$2\sqrt{cS+Ta}\ge c+a+S$。乘 $T$ 后配方得
$$
             (\sqrt{cS+Ta}-T)^2\le (T-c)(T-S),
$$
即 (1)。最后 $T-c=(1+\lambda)(T-T')/\lambda$ 给 (2)。空 $k$ 时三式同样成立，直接取 $T=T'=S=c=1,\ a=0$。

传格时保持每一行各自的正配分下界，先在未加角的两表传 $J,q_x,h_x$。原格 $J$ 与 $q_x$ 换到连续单位分别除以和乘以格胞磁单位，$h_x$ 数值不变。故 $\lambda,a,c$ 和三份配分比都是共同物理单位。上面仿射式直接给 $T'$ 极限，包括新合窗位于根上。取 $U_N$ 为格胞单位，格上 $b_N/U_N$ 趋于 $\lambda J_0/h_0$，给定实际行的全部升角公式同 09 单站扰动稿。没有将一个连续点源当作体密度。

## 对外窗求导的恒等式

在旧合窗增添一枚非负方向 $w$（由 $k$ 变化，$A$ 固定），记 $W_0=-D_w S,\ W_1=D_w a,\ W_2=D_w T,\ W_3=D_w c$。则
$$
 \begin{aligned}
         D_w J_1&=J_0(T W_0+S W_2)/S^2,\\
         D_w q_{x,1}&=(h_0/J_0)(a W_0+S W_1)/S^2,\\
         D_w h_1&=h_0\left[
            \frac{2(cS+Ta)W_0}{S^3}
             +\frac{S W_3-c W_0+a W_2+T W_1}{S^2}\right].
 \end{aligned}                                                      \tag{4}
$$
这是保留 $M(k)$ 分母的导数。式 (2) 本身只控制积分后的放大，未对单点微分声称同样的相对误差。
