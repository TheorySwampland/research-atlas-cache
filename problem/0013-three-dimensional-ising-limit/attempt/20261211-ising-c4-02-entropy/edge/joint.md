# 同一方向分布约束推进与平移速度

Lacia，`ising-max-02`。固定题定三维单位耦合最近邻、精确临界、零场、无限体积自由态的任一实际磁切线，采用增广网，去真空。沿用本端[速度 (1)–(4)](../front/velocity.md)（`d2ac209e`）、[适配标架](../front/hankel.md#适配标架中的四个复点)（`eb04774f`）和 t16y [各方向传播 (1)、(5)](../../20261211-scale-rigidity/traceprobe/tube.md)（`ca6ada9b`）的定义与候选输入。以下推导只用传播上盖、零旋转表示和速度稿的谱极限。不假设任何两枚光荷对易，不用伸缩不变概率。主端与子任务各自得到两种速度的比较，主端提出保留余弦乘积。

## 结论

令 $Z=\sqrt P$，$P$ 的低谱为全向光荷低谱交。令 $(d,\tau_0,\boldsymbol\tau)$ 为 $(D,4V_0,4\mathbf V)$ 的联合谱点，$\tau_u=u^0\tau_0-\mathbf u\cdot\boldsymbol\tau$。则存在一份依赖于此点的圆周概率 $\mu$，满足
$$
   \boxed{\quad
      d=\int n\,d\mu(n),\qquad
      \sqrt{\tau_u}\le\int \sqrt{u^0-\mathbf u\cdot n}\,d\mu(n)
      \quad(u^0\ge|\mathbf u|).
   \quad}                                                        \tag{1}
$$
所有单位方向 $n$ 另满足
$$
   \boxed{\qquad
       (n^\perp\cdot d)^2\le 2\tau_{(1,n)} .
   \qquad}                                                       \tag{2}
$$
因此有绝对常数 $C$ 使
$$
  \boxed{\quad
     |d-\boldsymbol\tau|\le1-\tau_0,\qquad
     \frac{1-|d|^2}{16}\le 1-\tau_0\le C\sqrt{1-|d|}.
  \quad}                                                         \tag{3}
$$
特别 $|D|=1$、$4V_0=1$ 在同一子空间上成立，在此处 $4\mathbf V=D$。还未证明这个子空间等于去真空全空间。$d=0,\boldsymbol\tau=0,\tau_0=1/2$ 与均匀 $\mu$ 已满足 (1)–(2)，因为 $\sqrt{1-x}\ge (1-x)/\sqrt2$ 于 $|x|\le1$。这仅检验所列不等式。

## 共同谱带的传递

给定 $a\in\mathbb R^2$，有限列未来因果 $u_j$ 及 $b_j\ge0$。写 $K_a=\sum a_iK_i$，$H_u=u^0E-\mathbf u\cdot\mathbf p$，置
$$
       A_h=e^{ihK_a}\prod_j\cos(h b_j\sqrt{H_{u_j}}),\qquad
       L(r)=\tfrac12\max_{|n|=1}
          \left(-r a\cdot n+\sum_j b_j\sqrt{u_j^0-\mathbf u_j\cdot n}\right).
$$
若 $v$ 支在 $Z\le r$，则当 $h\downarrow0$，
$$
              A_h v\text{ 支在 } Z\le r+hL(r)+O(h^2).             \tag{4}
$$
误差对 $r$ 的任一固定正紧段一致。确实，各方向先后作余弦时，$\sqrt{Q_n}$ 门槛各增加至多 $h b_j\sqrt{u_j^0-\mathbf u_j\cdot n}/2$。若原方向在推进 $g$ 下变为 $n'$，有 $U(g)Q_nU(g)^*=\alpha Q_{n'}$，$\alpha=(g(1,n))^0=1+h a\cdot n+O(h^2)$。故搬运后 $\sqrt{Q_{n'}}$ 门槛要除以 $\sqrt\alpha$。遍历 $n$ 即得 (4)。

取正紧区间 $I$，$F_I=\mathbf1_I(Z)$。考虑实参数 $\xi$ 上的有界算子
$$
            F_I e^{-i\xi Z/h} A_h e^{i\xi Z/h} F_I .
$$
按 $e^{i\xi\omega}$ 记频率，任一矩阵元的频率支撑均在
$$
              \omega\ge -\sup_{r\in I}L(r)-O(h).                    \tag{5}
$$
对固定 $h$，可先把输入与输出的 $Z$ 各按网格分段并用端点代替指数里的 $Z$。频率为输入值减输出值再除以 $h$，用 (4) 和网格宽度即得下盖。令网格趋零，所有配对均有与 $\xi$ 无关的界，可以在缓增分布中取极限。

另一方面，由[速度 (2)、(3)](../front/velocity.md)，当 $h\downarrow0$，上式逐点强趋
$$
          F_I e^{i\xi Z a\cdot D/2}
                    \prod_j\cos(\xi b_j\sqrt{V_{u_j}}) F_I .
$$
可用一份正半轴内光滑紧支、在 $I$ 邻域等于恒等的函数 $f$ 替换左右相位中的 $Z$，因两端均有 $F_I$。中间插入对应相位和其逆，$\xi\ne0$ 时逐项用缩参强预解收敛。负 $\xi$ 亦可将 $f$ 反号。$\xi=0$ 时直接强连续。故 (5) 去掉误差后传至该极限。

取同向量矩阵元。极限是联合谱正测度的有限次平移读数，在每份谱点上把余弦展开为取 $\pm$ 两端的等权平均。因此最小频率也满足 (5)，在联合谱几乎处处有
$$
         Z a\cdot D/2-\sum_j b_j\sqrt{V_{u_j}}
                         \ge-\sup_{r\in I}L(r).
$$
用可数有理端点的区间缩到每个正 $Z$，再由可数稠密参数延拓至全部 $a,b_j,u_j$。这一步也可对每个向量的谱概率分别做。对每点把 $-Za$ 改记为任意 $c\in\mathbb R^2$，得到
$$
       c\cdot d+\sum_j b_j\sqrt{\tau_{u_j}}
           \le \max_n\left(c\cdot n+
                     \sum_j b_j\sqrt{u_j^0-\mathbf u_j\cdot n}\right). \tag{6}
$$
这是闭约束，故在 $(D,4V_0,4\mathbf V)$ 的联合谱上处处成立。对固定有限列，(6) 说明左侧所测向量在右侧曲线的紧凸包加上后几坐标的负正交象限中。否则该闭凸集的分离泛函必有所有 $b_j\ge0$，与 (6) 矛盾。于是存在一份概率满足给定有限列的要求。圆周概率弱紧，所有约束闭，有限交性质给同一份 (1)。

## 零旋转下盖

令 $n$ 为水平单位向量，$n^\perp$ 为其正直角转向。记 $J$ 为正转动生成元。固定光矢量 $(1,n)$ 的零旋转生成元取 $N=K_{n^\perp}-J$。在 $n=e_1$，$u=t-x,w=t+x$ 中该实群将 $(u,w,y)$ 送到 $(u,w+2s y+s^2 u,y+s u)$。其适配标架中 $b=(E-p_x)/2$ 固定，横动量 $k$ 改变 $2sb$，故 $N=2bY$ 至多差整体符号，$Y=i\partial_k$。于是 $N,H_{(1,n)}=2b,Q_n=b(Y^2+\Lambda^2)$ 强对易，且
$$
                    N^2\le 2H_{(1,n)}Q_n.                           \tag{7}
$$
取 $I=[r_-,r_+]$，$v=F_Iv$。在 $e^{is f(Z)}v$ 中，$Q_n$ 仍支在 $[0,r_+^2]$。因此 $N/s,H_{(1,n)}/s^2$ 的联合分布支在闭集 $x^2\le2r_+^2 y$。共轭取 $s\to\infty$，由速度稿和 $J$ 与 $Z$ 对易，该联合分布弱趋于 $Z n^\perp\cdot D/2,V_{(1,n)}$ 在 $v$ 中的联合分布。第一项可直接在原零旋转群上作 (2) 的一阶相位微分，也可用群的局部坐标，把 $e^{itN/s}$ 拆为 $e^{itK_{n^\perp}/s}e^{-itJ/s}$ 和参数 $O_t(s^{-2})$ 的两推进一转动。共轭后的余项由强预解收敛给出的谱尾紧而强趋一。联合分布用两份相位酉的乘积取特征函数即可。缩小 $I$ 同上得到 (2)。

## 两种损失

在 (1) 中取 $u=(1,n)$ 后平方。用 Jensen 得 $|d-\boldsymbol\tau|\le1-\tau_0$。更精确地，若 $X$ 的律为 $\mu$，则
$$
    1-n\cdot d-\tau_{(1,n)}
        \ge\operatorname{Var}\sqrt{1-n\cdot X}
        \ge\tfrac18\operatorname{Var}(n\cdot X).
$$
末步在 $[0,\sqrt2]$ 上用平方函数的 Lipschitz 常数 $2\sqrt2$，以独立副本表示方差即可。对 $n$ 均匀平均给 (3) 第二组的首个不等式。

取 $d=\rho e$，$|e|=1$。对满足 $e\cdot n=c\in[0,1)$ 的两个方向平均 (2)，用 $e\cdot\boldsymbol\tau\ge\rho-1+\tau_0$，得
$$
     \tfrac12\rho^2(1-c^2)\le \tau_0-c\,e\cdot\boldsymbol\tau
                                \le(1-c)\tau_0+c(1-\rho).
$$
若 $\rho=1$，同除 $1-c$ 后令 $c\uparrow1$。否则取 $c=1-\sqrt{1-\rho}$，即得 (3) 末项。此证明没有将 $P$ 低带与任一 $Q_n$ 的谱投影交换。
