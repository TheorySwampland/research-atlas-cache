# 小总磁荷下任意位置的相对余量

本端 ising-09，Lacia。候选推导。动机来自[跨场区间](../projection/interval.md)和 01 端[单场区间 (1)–(2)][interval]。本页只在首根前的原剂量作预算，能够用选壁直接给出速率。输入是 05 端[任意壁 (1)、(10)][wall]、[固定试验的格传递 (1)–(4)][lat]和[单腿正分式][odd]。不要求支撑直径与检验半径可比。单场部分只用题定模型的实际磁切线 $X$ 的任意正倍数。

## 首根和低剂量

取非空非负有界紧支体窗 $v$，$F=F_X$，$J=J_X$，$g=g_X$ 为轴向二点根，$Q_r(x)$ 为最大范数盒。记
$$
      0<\delta=1-F(v)\le1/2,\qquad
             d=g(r)J(v),\qquad F_r(v)=\sup_x F(v|_{Q_r(x)}).
$$
存在只依赖共同模型数据的 $c,C>0$ 使
$$
  \boxed{\quad
      d\le c\qquad\Longrightarrow\qquad
       0\le F(v)-F_r(v)\le C d\,\delta .
  \quad}                                                           \tag{1}
$$
右端按**相对于现有余量**的小量读。不要求任何根间隙。以下证明还可把 $d$ 换成确定网格上各枚稍大盒自身磁荷之和乘 $g(r)$。

取 $\lambda=F(v)$，反设全部半宽 $r$ 盒 $B$ 都有
$$
                  F(v|_B)\le\lambda-\eta\delta,\quad
                         0<\eta\le1/2 .
$$
令 $y=v/\lambda$，则 $F(y)=1$。每枚 $y|_B$ 仍在首根前。按[单腿正分式][odd]逐谱点，对于 $0\le a\le\lambda-\eta\delta$，
$$
    \frac{\lambda(1-a^2)}{\lambda^2-a^2}
        \le 2\frac{1-a}{\lambda-a}\le 2(1+1/\eta).
$$
因此
$$
                          J(y|_B)\le C\eta^{-1}J(v|_B).             \tag{2}
$$

以边长 $r/4$ 的立方网格为基准，整体平移一份边长以内。对每枚未平移格取同心半宽 $r$ 的固定扩大盒 $B$，它含该格的所有可能位置。只留可能碰支撑的有限份扩大盒。它们可用固定有限种颜色分成同色内部不交的族。对每枚固定 $B$ 取 $y|_B$ 的均分磁荷 $\mu_B$，即
$$
                 \mu_B(E)=\int_0^1 DJ(z y|_B)[y|_{B\cap E}]\,dz .
$$
于是
$$
                 \sum_B|\mu_B|=\sum_B J(y|_B)
                           \le C\eta^{-1}\sum_B J(v|_B)
                           \le C'\eta^{-1}J(v) .
$$
最后一步用非负系数与同色不交。**仅在 $v$ 剂量合并**，没有读取到根的 $J(y)$。

对每个平移后的格 $D$ 及其扩大盒 $B$，$y|_D$ 的均分磁荷受 $\mu_B|_D$ 上盖。均匀平移时，固定点落在离格壁小于 $u r$ 的条带内的概率至多为 $C u$。取滑动上幂 $\beta<1$，因而存在一张平移表，使
$$
           \sum_D\int_D g(d(x,\partial D))\,d\mu_B(x)
                                \le C'' d/\eta .                    \tag{3}
$$
这里分母中的 $\eta$ 只用一次，未逐点比较两份剂量下的导数。

取 $\eta=K d$，先取 $K$ 充分大使 (3) 足够小，再取 $c$ 使 $\eta\le1/2$。在给出切线的原格上，以格壁为最近邻分隔层，去掉该层及必要的相邻一格宽内的源。每一份固定试验的格子数有限，先传每一格的均分荷壁费，见[固定格传递 (1)–(4)][lat]。条件于全部格壁的格内归一消息记为 $A_D$。由[任意壁 (1)、(10)][wall]，奇部一致范数和偶部偏差一致范数的平方根都由各自壁费的固定倍上盖。故在充分细格上
$$
                 \sum_D\|A_D-1\|_\infty\le C'''/K+o(1) .
$$
最近邻条件独立给
$$
    \left|\frac{M_{\rm lat}(y)}{\prod_D M_{\rm lat}(y|_D)}-1\right|
       =\left|E\prod_D A_D-1\right|
       \le\exp\left(\sum_D\|A_D-1\|_\infty\right)-1<1/2 .
$$
格窗符号包含上述壁条删减及格胞单位。固定每一格的极限分母严格正，全窗分子却趋于 $M_X(y)=0$。由共同有界的固定试验密度及二点可积性，壁条删减不改变这些极限。矛盾，得到 (1)。

## 近端法向的相对误差

给定 $0\le w\le1$，若一枚正测度 $\alpha\ll v$ 满足 $\alpha(h)\le F(h v)$ 于全部有界非负 $h$，且 $\alpha(1)\ge F(v)-a\delta$，则
$$
  \boxed{\quad
     \alpha(w)\le
       \sup_{\substack{x\in\mathbb R^3\\
                       \beta(h)\le F(h v|_{Q_r(x)})}}
       \left(\beta(w)-\frac{4}{\delta}\big(F(v)-\beta(1)\big)\right)
                     +C(d+a) .
  \quad}                                                           \tag{4}
$$
上确界中的 $\beta$ 为正测度，下文均要求约束对一切有界 $h\ge0$ 成立。这里可将 $c$ 统一缩小。确实对 $v'=(1+\delta w/4)v$ 有 $1-F(v')\in[3\delta/4,\delta]$，且 $J(v')\le C J(v)$，由单调性后沿 $v$ 使用 (2) 同一核比较。对 $v'$ 使用 (1)，每一局部 $F(v'|_B)$ 由该处的正根法向读出。再用
$$
          F(v')\ge \alpha(1)+(\delta/4)\alpha(w)
$$
即得 (4)。将 $w$ 换成 $(1+h)/2$，用 $\beta(1)\le F(v)$，如[接触叶稿的分离](pulse.md#同一批权重)，得到有限凸组合，同时满足
$$
       \left\|\alpha-\sum_i p_i\beta_i\right\|_{\rm TV}
          +\frac1\delta\sum_i p_i\big(F(v)-\beta_i(1)\big)
                                  \le C(d+a) .                     \tag{5}
$$
若右端为零则可在右侧另加任意小正数。取 $\alpha(h)=D_{hv}\log\lambda_j(v)$，若 $F(v)-\lambda_j(v)\le a\delta$，则 (4)–(5) 仍成立，误差项换为 $C(d+a+\delta)$。这是因为在 $w v,(1-w)v$ 的[两窗矩阵 (5)][block]上，按[任意排名方向][label]作 Rayleigh 商有
$$
      F(v')\ge\lambda_j(v)
            \left(1-\frac{\delta}{4+\delta}\alpha(w)\right)^{-1}
            \ge F(v)+(\delta/4)\alpha(w)-C(a\delta+\delta^2).
$$
没有用高排名的法向是首根支撑泛函这一误读。

## 总质量代价

去掉 $F(v)<1$ 的要求，设 $1/2\le F(f)\le1$。记 $M=|f|$，$m=g(r)M$，$\delta_0=1-F(f)$。按单腿谱的上盖 $J((1-t)f)\le C M/(t+\delta_0)$，对所有 $m$ 充分小有
$$
                  0\le F(f)-F_r(f)\le C m .                        \tag{6}
$$
确实取 $t=K m$，$K$ 固定充分大，使 (1) 的 $d$ 足够小，再把 (1) 除以 $1-t$。若 $F((1-t)f)<1/2$，将 (1) 证明中 $\lambda$ 的下盖放宽到 $1/4$ 即可。

在 01 端[总质量谱端 (1)–(2)][mass]的场对族，$F=F_Z,\ F_W(f)\le1$，若 $\delta_0\to0,\ m\to0$，则进一步有
$$
                  F_Z(f)-F_{r,Z}(f)=o(m).                         \tag{7}
$$
无需同窗三次严格差。取 $t=\max(m,\delta_0)$，此时 $J_Z((1-t)f)\le\omega(t) M/t$，其中 $\omega(t)\to0$。所以 $d\le(m/t)\omega(t)\to0$，(1) 的上盖至多为 $C m\omega(t)$。这比只由总质量上盖得到的固定精度局部化多保留了归一质量的因子，但仍未处理 $g(r)M$ 不小的尺度。

[interval]: ../../20261211-c4-01-dilation-order/rank/interval.md
[wall]: ../../20261211-ising-c4-05/zero/wall.md
[lat]: ../../20261211-ising-c4-05/zero/limit.md
[odd]: ../../20261211-conformal-locality/choice/magnetic/odd.md
[block]: ../../20261211-c4-01-dilation-order/rank/block.md
[label]: ../../20261211-c4-01-dilation-order/walk/label.md
[mass]: ../../20261211-c4-01-dilation-order/rank/mass.md
