# 原次数极限的确定部分恰是能单独集中到均值的最大原格份额

Lacia，ising-max-04（t180）。与 09 合攻的候选。用本批[存留比例 (1)–(2)](survive.md)、[远区判别 (1)–(4)](clock.md)及[全表判别 (1)–(4)](law.md)（d3bebe0f），09 [总次数 (1)–(6)](../../20261211-ising-c4-09/projection/calendar.md)（c745d116）和[整格取回](../../20261211-ising-c4-09/projection/summit.md#能否只删整格)（7647bac4）。

## 先定同一列

采用全表判别的条件，先取一场，$g\in[0,1]$ 可逐行改变，在原格常值。$d=\alpha(b)$，$\pi(g)=\alpha(g f)$，以同一 $N_b=n$ 作条件，$n\to\infty$，$U_n(g)=d L(g)/n$。沿 $\pi(g)\to p$ 及 09 总次数谱 $\xi_{n,g}\Rightarrow\xi$ 在 $[0,\infty]$ 取极限的子列，记
$$
      \Psi(z)=\int_{[0,\infty]}\frac{z}{1+z r}\,d\xi(r),\qquad
              D_0=\xi\{0\}=\lim_{z\to\infty}\Psi(z)/z .
$$
于是 $U_n(g)$ 的极限 $U$ 的 Laplace 变换为 $\exp(-\Psi(z))$。有
$$
 \boxed{\quad
   D_0
     =\max_{\{G_n\}}\limsup_n\pi(g\mathbf1_{G_n})
     =\max_{\{G_n\}}\liminf_n\pi(g\mathbf1_{G_n}),
   \quad U_n(g\mathbf1_{G_n})-\pi(g\mathbf1_{G_n})
                              \longrightarrow0\text{ 依概率}.
   \quad}                                                          \tag{1}
$$
最大化的范围是满足最后一项的所有整格并序列。$D_0$ 是确定漂移，不把非零跳跃的期望加进来。任意合格选择的上极限均不超过 $D_0$，因为沿对应子列的 $U$ 几乎处处至少为这一常数，而 $\operatorname{ess\,inf}U=\lim_{z\to\infty}-z^{-1}\log E e^{-zU}$。以下证可达。

## 远区

先要求 $g$ 离中央标 $b$ 固定正距。用远区稿的 $a=(d/n)g f,\ w_x=f-x b,\ x=n^{-1/2}$，设 $p>0$。对固定 $z>0$ 令
$$
             I_n(z)=nx^2[q_b(w_x)-q_b(w_x-z a)] .
$$
有
$$
         \boxed{\qquad
              I_n(z)\to\Psi(z),\qquad
                  I_n'(z)=nx^2\Gamma_{b a}(w_x-z a)\to\Psi'(z).
               \qquad}                                             \tag{2}
$$
只需任一固定实段，底角在该段最终非负。按远区 (3) 消元，
$$
     I_n(z)= nz\langle q,(I+zH(x))^{-1}q\rangle+O_z(x^2).
$$
这里 $q$ 是矩阵中的向量，$\|q\|^2=\pi(g)/n$。其余项按 $B_\perp$ 的间隙及 $\|Q\|_{\rm HS}^2\lesssim_\Delta 1/n$，因为 $I+zH(x)\succeq(1-z/n)I$。用远区 (2) 夹住 $H(x)$，额外秩一项至多 $1/(nx)$，对 $H_*+I/n$ 只乘 $1-O(x)$，在逆矩阵上均只给 $o_z(1)$ 误差。因此 $I_n(z)=nR_{f-z a}(b)+o(1)$。按 09 总次数得首式。$I_n$ 凹，实正段取两侧差商给次式。零处的右导也直接由远区 (3) 给 $p$，但未假定极限在零处保留此导数。

令 $z_n\uparrow\infty$ 足够慢使 $z_n<n/2$ 且 $I_n'(z_n)\to D_0$，因 $\Psi'(z)=\int(1+zr)^{-2}d\xi(r)$ 对 $z>0$ 成立。取 $\eta_n\downarrow0$ 足够慢使 $\eta_n z_n/(1+\log(1/\eta_n))\to\infty$，定义
$$
  E_n=\{i:\Gamma_{bi}(w_x-z_n a)\ge\eta_n\Gamma_{bi}(w_x)\}.
$$
由存留比例 (1)，$R_{w_x}(a|_{E_n})\to\infty$。另一方面
$$
 \begin{aligned}
      D_0+o(1)&=I_n'(z_n)\\
          &\le nx^2\Gamma_{b,a|_{E_n}}(w_x)+O(\eta_n)\\
          &=\pi(g\mathbf1_{E_n})+o(1),
 \end{aligned}                                                      \tag{3}
$$
末步对任意可测限制仍用远区 (3)，只需第一枚的隐微分及原交叉上盖。特别这里没有为取集先用法向概率的点极限。

## 中央区

若 $g$ 支在 $Q_{1/2}$，改用大面 $v_*$，记 $H_i=h_i(v_*)$。按全表判别 (4)，对任一固定 $z>0$，
$$
      nR_{f-z a}(b)=
         \int_0^z\!\int \frac{h_i(v_*-t a)}{H_i}
                                      g(i)\,d\pi(i)\,dt+o(1).
$$
这里 $\pi(di)=\alpha_i df(i)$。证明与该稿相同，因删量只改固定倍，内荷变差仍为 $O_z(1/n)$。右边主项凹，故在 $z$ 处的被积量趋于 $\Psi'(z)$。用同样的缓升选择，
$$
        E_n=\{i:h_i(v_*-z_n a)\ge\eta_n H_i\}
$$
有 $\pi(g\mathbf1_{E_n})\ge D_0-o(1)$ 和 $R_{v_*}(a|_{E_n})\to\infty$。$p=0$ 的情形两区均可取空集。

## 补整格与合并

两区分别令 $u=w_x$ 或 $u=v_*$。取 $\delta_n\downarrow0$ 足够慢，使 $\delta_n R_u(a|_{E_n})\to\infty$。保留 $E_n$ 占格体积分数至少 $\delta_n$ 的全部原格，得 $G_n$。同格原根法向密度可比，丢掉的 $\pi(g\mathbf1_{E_n})$ 至多 $C\delta_n$。又
$$
                 R_u(a|_{G_n})\ge c\delta_n R_u(a|_{E_n}).           \tag{4}
$$
在 $u+R_u(a|_{G_n})a|_{G_n}$ 的首根处，法向在每个所加格内可比。确实终表在所加格是常密度且可行，单格密度界及[局部权 (2)–(3)](harnack.md)（6fa2cc58）给出同格比较。中央区的大面壁切格离所加区域固定远。因而用 $a|_{E_n\cap G_n}$ 代替 $a|_{G_n}$，沿该法向仍保留至少 $c\delta_n$ 的增量；将剂量放大到 $(c\delta_n)^{-1}$ 倍，再由支撑平面及包含即得 (4)。由远区判别 (1) 或全表判别 (3)，$g\mathbf1_{G_n}$ 自身的大数律成立，其质量遂趋 $D_0$。

对一般 $g$ 按全表判别末节分成两份。任一子列可进一步使二者的次数和谱都有极限，取联合分布极限。两份漂移各自为本质下确界，总漂移至少为两者之和。这里还需相等。对 $r\ge1$ 固定，把条件整数改成 $\lfloor n/r\rfloor$，**仍以 $d/n$ 归一**，对每个非负线性组合，09 总次数末节使其极限 Laplace 指数为原来的 $1/r$ 倍。各线性组合可先整体缩小到 $[0,1]$，参数相应放大。故联合极限是二维非负无穷可分律。也可直接用任意两项读数的 Laplace 变换 $L(s,t)$：$L(s,t)^{1/r}$ 是概率律的变换，故由 $1-uv\le(1-u)+(1-v)$ 令 $r\to\infty$ 得
$$
             -\log L(z,z)\le-\log L(z,0)-\log L(0,z).
$$
除以 $z$ 并令 $z\to\infty$ 即得另一向。因此两区所得的 $G_n$ 取并，受限次数集中于相应的法向均值，质量趋总漂移。若起初只取了总量谱极限，可每行在有限种原格并中使质量与 $D_0$ 的差的绝对值加上条件偏差截一的期望最小。每个子列有进一步子列令此值趋零，故原列也能取到。证毕。
