# 临界三阶尾与方差加权的位置集中

本端 ising-c2-08，Lacia。[位置重权稿](weight.md)的记号、归一和候选上游沿用。设 $E\in L^2(dm)$，不要求 $Cd=0$，允许该稿所述无限中心测度。$\rho_\omega$ 是每个角参数的无量纲位置概率，均值零、方差一，$\rho$ 是按 $d$ 的角概率 $\sigma_d$ 平均所得的边缘律，$X=|y|$。记 $D=m\partial_m$，并写
$$
   \pi_\omega(dy)=y^2\rho_\omega(dy),\qquad
          T(t)=\int_{1<X\le t} X^3\,d\rho .
$$
每份 $\pi_\omega$ 都是概率。

## 结果

在上述假设下
$$
 \boxed{\qquad T(t)=o((\log t)^4)\quad(t\to\infty).\qquad}            \tag{1}
$$
若另有 $DE\in L^2(dm)$，则
$$
  \boxed{\begin{aligned}
       &T(t)=o((\log t)^2),\qquad
             \int_{t<X<2t} X^3d\rho=o(\log t),\\
       &\int d\sigma_d\!
        \int_{1<|y|\le t}\!\!|y|^3\,\rho_\omega(dy)\,
           \pi_\omega\{|y'/y-1|>\epsilon\}
                        \le C_\epsilon+o(\sqrt{T(t)})
             \qquad (\epsilon>0).
  \end{aligned}}                                                    \tag{2}
$$
末行的渐近写法用于 $T(t)\to\infty$，有界时只保留一致上盖。特别若三阶矩发散，在三阶尾归一后的样本上，第二枚由方差加权的样本必须与第一枚**同号且相对距离趋零**。这不表示在原条件概率中存在单点原子。若有固定 $\epsilon,\eta>0$ 使充分大 $|y|$ 时上述条件偏离概率至少为 $\eta$，则 (2) 已给出三阶矩有限。

## 负阶图界的代价

令 $\mathcal H^\delta$ 仍按质量权 $(1+m^2)^{\delta/2}$ 定义。02 [全轨道速度的图解析性](../../20261211-ising-c4-02-entropy/infinite/speed.md) 给 $E=(1+m^2)Y_1-e$ 的
$$
           \|D^j E\|_{\mathcal H^{-1}}\le C^{j+1}j! .
$$
因为 $Y_{e^t}(m)=Y_1(e^{-t}m)$ 在 $t=0$ 附近于 $\mathcal H^1$ 全纯。于是
$$
        \|D E\|_{\mathcal H^{-\delta}}=o(1/\delta)
                                        \quad(\delta\downarrow0).
                                                                    \tag{3}
$$
给出避免额外对数损失的证明。置 $u=\log m$，$b(u)=e^{u/2}E(e^u)$，$w(u)=(1+e^{2u})^{-1/2}$。$w\partial^j b$ 的二次范数有上述同型界，$b\in L^2(du)$。取 $b_k(u)=e^{-(u-k)^2} b(u)$，$k\in\mathbb Z$。有
$$
 \sum_k\|b_k\|^2<\infty,\qquad
       \sum_k w(k)^2\|\partial^n b_k\|^2\le C^{2n+2}(n!)^2 .
$$
确实 $w(k)\le e^{|u-k|}w(u)$，Gaussian 各阶导数在单位复圆上用 Cauchy 至多 $C^{l+1}l!e^{-(u-k)^2/2}$，用乘积法则与平方和三角不等式。按单个 $k$ 作 Fourier 插值，再对 $k>K$ 用 Hölder，得
$$
 \sum_{k>K}w(k)^{2/n}\|\partial b_k\|^2
     \le C n^2 \Big(\sum_{k>K}\|b_k\|^2\Big)^{1-1/n}.
$$
取 $n=\lceil1/\delta\rceil$。$u>K+2$ 时用最近整数的那一项还原 $\partial b$，扣除 Gaussian 自身的导数只需 $C\|b\|$。其余 $u\le K+2$ 用固定局部权 $w$ 即有二次范数上盖。先送 $\delta\to0$ 再送 $K\to\infty$，得到 (3)。因此[重权式 (3)](weight.md#相位微分消项)中的 $\|\mathcal L_g\|_{\mathcal H^{-\delta}}=o(1/\delta)$，因为剖面的两项积分常数在 $0<\delta\le1/4$ 上一致。

## 对数四次上界

以[重权稿 (5)–(6)](weight.md#方差加权的概率)的 $P=h_\epsilon a$ 作测试，记 $U_\beta=1+\int_{X>1} X^{3-\beta}d\rho$。为省掉长度分环的求和损失，用
$$
             P_v=\lambda^{v-\delta}P,\qquad 0\le\Re v\le1 .
$$
固定内截断时长度支撑离零，上式关于 $v$ 在质量图全纯。对 $v=i\tau$ 用普通范数，对 $v=1+i\tau$ 用质量图，直接按重权稿的导数估计得
$$
    \|P_{i\tau} Z\|+\|P_{1+i\tau} Z\|_{\mathcal H^1}
                  \le C(1+|\tau|)\sqrt{U_{2\beta-2\delta}} .
$$
两端的平方权都是 $\lambda^{2\beta-2\delta}$ 乘方差概率及 $d\lambda/\lambda^2$。令 $0<\beta\le1/2,\ \delta=\beta/4$。在有限质量带上对 $(1+\mathsf M^2)^{v/2}P_vZ$ 乘 $e^{v^2}$ 用三线定理，然后去带，得到
$\|PZ\|_{\mathcal H^\delta}\le C\sqrt{U_{3\beta/2}}$。故 (3) 及重权式 (6) 给
$$
              \beta U_\beta\le C+o(1/\beta)\sqrt{U_{3\beta/2}} .
$$
取 $\beta_j=(1/2)(2/3)^j$，则 $b_j=\beta_j^4 U_{\beta_j}$ 满足 $b_j\le C\beta_j^3+o(1)\sqrt{b_{j-1}}$，先有界再趋零。由单调性用中间参数，在 $1<X\le t$ 取 $\beta=1/\log t$ 即得 (1)。

## 普通散度下的壳层

以下另用 $DE\in L^2$，所以 $\mathcal L_g\in L^2$。可分别取 $g$ 支在正半轴和负半轴，只需有光滑离零紧窗 $k$ 满足 $k'=xg'-g$。例如取 $g$ 为各自半轴内非零光滑紧窗的导数。令 $\chi=g'$，$\psi=x^2\chi$。取
$$
      u=-\log\lambda,\qquad
      P=f(u)\pi_\omega(\chi(\lambda\,\cdot\,)),\qquad
                  f\in C_c^\infty(0,\infty).
$$
这正是[重权式 (5)](weight.md)取 $h(\lambda^2)=\lambda^{-2}f(u)$。写
$$
 \begin{aligned}
     M(u)&=\sigma^2 e^u\int
                  \pi_\omega(\chi(e^{-u}\,\cdot\,))^2\,d\sigma_d,\\
     V(u)&=\sigma^2 e^u\int
                  \operatorname{Var}_{\pi_\omega}
                         (\chi(e^{-u}\,\cdot\,))\,d\sigma_d .
 \end{aligned}
$$
两者连续非负，$M$ 可微。$PZ$ 的范数平方为 $\int f^2 M\,du$。因此由 Riesz 表示，存在 $b\in L^2(0,\infty)$ 使
$$
                -\langle PZ,\mathcal L_g\rangle
                               =\int f b\sqrt M\,du .
$$
另一方面重权式 (5) 首行是 $\int(f V-f'M/2)du$。末行是 $\int(f a_0+f'a_1)du$，其中 $|a_0|+|a_1|+|a_1'|\le C e^{-u}$。这是因为 $p_\omega(\chi),p_\omega(\psi),p_\omega(\psi'),p_\omega(x\chi)$ 及其 $u$ 导数都为 $O(\lambda^2)$，每个剖面支离零，其 Euler 导数同样。故
$$
       \boxed{\qquad
             V+\tfrac12 M'= b\sqrt M+O(e^{-u}).
           \qquad}                                                  \tag{4}
$$
这是真实条件样本之间的方差，无需任何离散化。

令 $\mathcal M(U)=\int_0^U M$，$\mathcal V(U)=\int_0^U V$。若 $\mathcal M$ 无界，则对 (4) 积分并对 $b$ 先去尾，用 Cauchy 得
$$
          \mathcal V(U)+M(U)/2\le C+o(\sqrt{\mathcal M(U)}) .
                                                                    \tag{5}
$$
若 $\mathcal M$ 有界，左边有界。前一种情况还给 $\mathcal M(U)=o(U^2)$，因为 $\sqrt{\mathcal M}$ 的导数在 $\mathcal M>0$ 后趋零。因此无论哪种情况都有 $M(U)=o(U)$，以及 $\mathcal V(U)=o(U)$。对正负两侧的 $\chi$ 分别应用这些结论。

## 两次条件取样

由换元 $x=e^{-u}|y|$，
$$
  \mathcal M(U)+\mathcal V(U)
      =\sigma^2\int |y|^3 d\rho(y)
          \int_{e^{-U}|y|}^{|y|}
                \chi(\operatorname{sgn}(y)x)^2\frac{dx}{x^2}.
$$
取两侧测试相加。两者的支撑同属 $0<c<|x|<C$ 且各不为零。于是 $T(t)=o((\log t)^2)$。同样在 $u=\log t+O(1)$ 的固定宽度窗积分，覆盖 $t<X<2t$，由 $M(u)=o(u),\ \mathcal V(u)=o(u)$ 得第二个结论。

最后固定 $\epsilon>0$，在 $\mathcal V(U)$ 中用两份 $\pi_\omega$ 独立样本写方差。对第一枚 $y>0$，第二枚比值为 $r=y'/y$，在上述 $x$ 换元后读到
$$
         \tfrac12\int_{e^{-U}|y|}^{|y|}
                              \big(\chi(x)-\chi(rx)\big)^2\frac{dx}{x^2}.
$$
这里取正半轴的 $\chi$。只在 $x\in[c,C]$ 积分时，上式对 $|r-1|\ge\epsilon$ 有严格正的统一下界。确实 $r\le0$、$r$ 很小或很大时第二项为零。其余由连续性与紧性，若等号为零，则 $\chi(rx)=\chi(x)$ 对该段所有 $x$ 成立。迭代即可从任一非零点得到矛盾。负半轴的样本同理。

令 $U=\log(t/c)$，则 $C\le|y|\le t$ 时覆盖整个 $[c,C]$。由 (5) 知偏离概率的加权积分至多 $C_\epsilon+o(\sqrt{1+T(Ct/c)})$。为把上界改回 $T(t)$，在固定宽度的 $[U-C',U+C']$，(4) 及 Cauchy 直接给
$$
      \int_{U-C'}^{U+C'} M
           \le C_{C'}(1+M(U-C')) .
$$
例如由 $M'\le M+|b|^2+C$ 积分即可。取 $C'$ 足够大，使 $\mathcal M(U-C')\le C(1+T(t))$，由 (5) 有 $M(U-C')\le C+o(\sqrt{1+T(t)})$。因此 $\mathcal M(U)\le C(1+T(t))$，直接代入 (5) 即得 (2) 末行。此处未假定 $T$ 的倍增性。

**局限。** 若只有 $E\in L^2$，(3) 不能直接替换成普通 $L^2$，故上述方差分解尚未覆盖该分支。即使 (2) 成立，权重很小的单个远位置仍允许占据几乎全部条件方差。
