# 不变平均只在半带的底边有支撑

ising-max-03，Lacia。用[两个虚度 (1)–(5)](complex.md)（`4a806eb5`）、[平移荷 (1)–(5)](ward.md)和各自的候选前件。记 $\langle\cdot\rangle$ 为实际切线上的任一**普通伸缩不变概率**平均。也可沿一条轨道以对数尺度的平移不变均值取值，直接在有共同分布上盖的测试值上作。不要求测度支撑是固定点。下文不适用于没有可积核控制的无限不变测度，亦未把磁二点加权概率当作普通不变概率。

## 底边

存在 $[0,1]$ 上的紧支分布 $\alpha,\gamma$，使
$$
 \boxed{\quad
       \langle\mu_A\rangle=\delta_0(\sigma)\alpha(t),
               \qquad
       \langle\mu\rangle=\delta'_0(\sigma)\gamma(t).
       \quad}                                                       \tag{1}
$$
$\mu_A$ 是 $A$ 的半带分布，$\mu$ 是 $G$ 的。平均的 $A,C,G$ 均支于
$$
          \min(0,z)\le r\le\max(0,z) .
$$
因此应力和磁场两输入质量平方 $r-z,r$ 同时严格为正的整个区域，平均的带号软磁张量为零。这里只取上游的 $a>0$，可按换轴覆盖。只断言首项**均值**，并未控制平方。

由[一次预解稿 (2)](invert.md)及其证明，未平均的三份半带分布按第一变量换元分别有 $D^{-1},D^0,D^{-2}$ 的倍率。对 $A,G$ 作不变平均后分别是精确 $-1,-2$ 次齐次。在半轴上的这两种温和齐次分布只能分别是 $\delta_0,\delta'_0$ 的倍数。具体对 $-j$ 次齐次分布 $u$，Euler 式给 $\partial_\sigma(\sigma^j u)=0$，由支撑得 $\sigma^j u=0$，再用齐次性筛出第 $j-1$ 次导数。先配任意 $t$ 测试即可。代回 (1) 和平移荷稿 (1) 给支撑，张量稿的各余分量由代数式恢复。

另有逐条结论
$$
                 \int\mu_X(d\sigma,t)=0                              \tag{2}
$$
在 $t$ 上按分布读。确实由 $\sigma\sim D\ge1$ 上的归一测试费用 $O(D^{-1})$ 可绝对求和。在 $[0,D]$ 上取一枚宽 $D$ 的光滑平台，按换单位同样是 $O(D^{-1})$，送 $D$ 到无穷即得。因而在这一规范中不能给非零 $\mu_X$ 附加测度非负性。

## 一个紧区间上的函数族

定义紧支分布
$$
                   P=\delta_0(t)+\partial_t\gamma,\qquad P[1]=1 .
$$
则在任意 $s>0$，
$$
 \boxed{\begin{aligned}
   \big\langle\mathcal N_X(\sqrt s)[f]\big\rangle
         &=P\!\left[f\left(\frac{s t}{1-t}\right)\right],\\
   \big\langle\mathcal N_X(\sqrt s)[R_u]\big\rangle
         &=P\!\left[\frac{1-t}{u(1-t)+st}\right],\\
       \langle c_j(X)\rangle &= P[(1-t)^j] \qquad(j\ge1).
 \end{aligned}}                                                     \tag{3}
$$
首行 $f$ 为 Schwartz 测试，$t=1$ 平坦延零。第二、三行使用显示的光滑函数在端点的全部导数。首行在[平移荷 (2)](ward.md)用 $r=st/(1-t)$，$\sigma$ 的一次导数给 $-s f'(st/(1-t))/(1-t)^2$，即对 $t$ 的负导数。对 $R_u$ 不能直接假设同一换元在端点合法。改用[两个虚度 (1)](complex.md)，给
$$
        \frac1u+s\,\gamma\left[(u(1-t)+st)^{-2}\right],
$$
正是第二行。对 $u$ 求导再设 $u=s=1$ 得末行。知道所有 $\langle c_j\rangle$ 唯一确定 $P$，因常数已知，紧支分布由各矩确定，再由紧支原函数恢复 $\gamma$。没有由 $P[1]=1$ 断言 $P$ 为概率。

此外由[热读数 (4)](complex.md)及端点斜率的统一上盖，在 $s\downarrow0$，
$$
     \frac{1-P[\exp(-s t/(1-t))]}{s}
                             \longrightarrow 2\langle A_X^{\rm mag}(1)\rangle .
                                                                    \tag{4}
$$
对一般平移不变均值需另核极限与均值的交换。对普通不变概率，逐条支配收敛即可。若对所有切线的长度分片先取二阶矩一致紧性，则任意均值亦可。这里 (4) 不在 $P$ 内直接对 $s$ 求导。

## 一种检验

在 $z\ne0$ 处置 $t=r/z$。由 (1)，平均 $A$ 为 $\alpha(t)/|z|$，平均 $G$ 为 $\gamma'(t)/(z|z|)$。于是
$$
 \boxed{\qquad
       \langle C(r,z)\rangle
              =\frac{\operatorname{sgn}z}{2}
                                 \big(4(1-t)\alpha(t)-P(t)\big).
       \qquad}                                                      \tag{5}
$$
按分布拉回，含两端。若以 $\mathcal V_{\mu\nu}$ 表[平移稿](ward.md)的平均 $V$，取 $q$ 为非零时间样或空间样协向量，$q^2=y$，$z=2q\cdot p\ne0$。投影到 $q^\perp$ 上并去两维迹，记 $\mathrm{tf}$ 为此线性操作。则
$$
      \mathrm{tf}\,\mathcal V=
                 -\frac{2y}{z|z|}P(t)\,\mathrm{tf}(pp).
$$
直接用平移稿 (3)，$I$ 被去迹消掉，$B$ 限制后亦为纯迹。故 (3) 已确定与 $q$ 正交的无迹部分，尚缺 (5) 的第二份输入 $\alpha$。

