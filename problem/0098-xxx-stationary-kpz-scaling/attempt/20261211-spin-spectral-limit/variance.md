# 逐动量极限、方差与两侧谱常数

端名 `atlas-98`，Lacia，2026-12-11。本次纸面推导。这里强化 [时间极限](limit.md)，控制到零动量，从而确定原题中唯一可能的尺度并得到一对精确谱尾等价式。未给出 Prähofer–Spohn 函数的识别。

## 结果

记 $F(k,t)=4\sum_x e^{-ikx}C(x,t)$，$M_2(t)=4\sum_x x^2 C(x,t)$。取 [时间极限](limit.md) 式 (2)–(3) 的对称频率概率律 $\mathcal L_*$ 和连续乘子 $\mathcal F$。对每个固定实数 $t$，
\[
 \boxed{\displaystyle
 \frac{2(1-F(p/N,N^{3/2}t))}{p^2}
 \ \xrightarrow[N\to\infty]{\text{局部一致}}\
 \frac{2(1-\mathcal F(p|t|^{2/3}))}{p^2}}
 \tag{1}
\]
两端在零点连续延拓。特别地有
\[
 \boxed{\displaystyle
 D_*=\lim_{p\to0}\frac{2(1-\mathcal F(p))}{p^2}
    =\lim_{t\to+\infty}\frac{M_2(t)}{t^{4/3}}
    \ \in(0,\infty).}
 \tag{2}
\]
令 $\mu^j_0$ 表示 $j_x=(\boldsymbol S_x\times\boldsymbol S_{x+1})^z$ 的零动量时间谱，归一约定见 [输运幂次](scaling.md) 式 (4)，总质量 $1/8$。写 $I=\int_0^\infty(1-\cos x)x^{-7/3}dx$。则
\[
 \boxed{\begin{aligned}
 \lim_{R\to\infty} R^{4/3}\mathcal L_*\{|v|>R\}
     &=\frac{3D_*}{8I},\\
 \lim_{w\downarrow0}w^{-2/3}\mu^j_0([-w,w])
     &=\frac{3D_*}{16I}.
 \end{aligned}}
 \tag{3}
\]
特别地，极限频率律的非负绝对矩恰在阶数小于 $4/3$ 时有限。

## 一致的时间演化比较

以下符号 $L_b,\Delta,H=N/b^2,Y,P$ 见 [跨尺度比较](bridge.md) 式 (1)、(4)、(7)–(10)，取 $1\le b\le\sqrt N$。$q=2S_0^z$。该文平均 $P=P(z(k))$ 是共同谱上的收缩。任一 (4) 式的差都满足
\[
 \begin{aligned}
 \|P N^{3/2}\Delta q\|_k&\le
 C N|1-e^{ik}|\sqrt{H\log R}\,R^{-63/2},\\
 \|(1-P)q\|_k&\le C N|k|R^{62}/H
 \end{aligned}
 \tag{4}
\]
对充分大的任意 $R$ 成立。第一行由 $i\Delta q=b^{-2}(1-T)Y$ 和 [首槽估计](first-slot.md) 式 (1) 直接得到。第二行是原相位估计，无需对 $k$ 积分。

$\Delta$ 可以是复值，但时间指数始终只使用实部。因 $|e^{iu}-1|\le\min(2,|u|)$，将 $q=Pq+(1-P)q$ 代入，用乘子的交换性和 $|\operatorname{Re}\Delta|\le|\Delta|$，有
\[
 \|(e^{it N^{3/2}\operatorname{Re}\Delta}-1)q\|_k
 \le C(1+|t|)N|k|
    \left[\sqrt{H\log R}\,R^{-63/2}+R^{62}/H\right].
\]
当 $H$ 充分大时取 $R=H^{2/125}$，当 $H$ 有界时取固定大常数。两项的幂次分别为 $-1/250$ 和 $-1/125$，吸收对数后可取 $\gamma=1/300$。从 $1$ 倍增到 $b$，最后一步比值至多二，基本差也加上，就得到
\[
 \|(e^{it N^{3/2}\omega}
       -e^{it N^{3/2}\operatorname{Re} L_b})q\|_k
 \le C(1+|t|)N|k|
       \left[(b^2/N)^\gamma+\sqrt N |k|\right].
 \tag{5}
\]
最后一项是从 $\operatorname{Re}(T^{-1}\omega)$ 到 $\omega$ 的代价，由 $\|\omega q\|_k=|1-e^{ik}|/\sqrt2$ 和 $|1-e^{ik}|\le|k|$ 即得。比较仅用幺模指数，所以没有将复值外推变量当成时间生成元。

## 到零点的连续收敛

固定 $0<\xi<1$，取 $b=\lceil\xi\sqrt N\rceil$。定义
\[
 A_{N,t}(p)=\frac{\|(e^{it N^{3/2}\omega}-1)q\|_{p/N}}{|p|},\qquad
 B_{N,\xi,t}(p)=\frac{\|(e^{it N^{3/2}\operatorname{Re} L_b}-1)q\|_{p/N}}{|p|}.
\]
$A_{N,t}^2$ 是 (1) 的左侧。由题定有限时间的空间尾和反射对称，$A_{N,t}$ 有非负连续延拓，且 $A_{N,t}(0)^2=M_2(N^{3/2}t)/N^2$。$B_{N,\xi,t}$ 适用 [固定列表](finite-list.md) 式 (1)。确实每个正标签为 $(jb,\pm\sqrt{j^2 b^2-1})$，重复则完全相同，不同的极限对均分离。$N^{3/2}L_b$ 的有限和系数趋于 [时间极限](limit.md) 式 (4) 的固定系数，圆周函数在 $C^1$ 中收敛。故 $B_{N,\xi,t}$ 有连续延拓并在紧集上一致收敛。

由反三角不等式，(5) 在 $|p|\le K$ 上给
\[
 |A_{N,t}(p)-B_{N,\xi,t}(p)|
 \le C(1+|t|)\left[(b^2/N)^\gamma+K/\sqrt N\right].
\]
先有几乎处处的界，再由连续性得到处处的界。任取两个 $N$，用同一个 $\xi$ 作逼近，先让两个 $N$ 趋于无穷，再让 $\xi$ 趋零。这证明 $A_{N,t}$ 在紧集上一致为 Cauchy 族。其连续极限的平方由 [时间极限](limit.md) 式 (2) 在 $p\ne0$ 处唯一确定，即得 (1)。取 $t=1$ 并在零点评价给出 (2) 中两极限的相等及有限性。此时只知道 $D_*\ge0$。

## 零动量正性

按 paper-98 对首版的复核建议，这一步可以只用零动量的单个载体。由有限的极限及小时间下的 $M_2(t)\le t^2/2$ 得 $V(0,t)=M_2(t)/4\le C t^{4/3}$，这里 $V(k,t)$ 沿用 [输运幂次](scaling.md) 式 (4)。取 $t=1/w$，由内带的非负谱核下界得 $\mu^j_0([-w,w])\le C w^{2/3}$。因而
\[
 2\int_{|\omega|>w}\frac{d\mu^j_0(\omega)}{|\omega|}
 \le C' w^{-1/3}
\]
由二倍区间求和成立。在该文式 (8)–(9) 取 $k=0$、$A=\lceil K w^{-1/3}\rceil$，标签 $(A,A)$ 的切口量 $Y$ 满足 $|(j_0,Y)_0|\ge cA$、$\|Y\|_0\le C A^2$。外带贡献由上式控制，取固定 $K$ 足够大即不超过 $cA/2$。故 Cauchy–Schwarz 给 $\mu^j_0([-w,w])\ge c_K w^{2/3}$。再对 $t=1/w$ 用内带核下界，有 $V(0,t)\ge c'_K t^{4/3}$，从而 $D_*>0$。此证明没有用轨道微分或临界尾部的预设结论。

## 频率尾的常数

设 $V$ 的律为 $\mathcal L_*$。有
\[
 1-\mathbb E\cos(uV)=1-\mathcal F(|u|^{2/3})
       =D_*|u|^{4/3}/2+o(|u|^{4/3}) \quad(u\to0),
\]
左侧在全线至多为 $C|u|^{4/3}$。考虑两个离开原点局部有限的对称测度
\[
 \sigma_R=R^{4/3}\operatorname{Law}(V/R),\qquad
 d\tau_t(x)=4 t^{2/3} x^{-2}\,d\mu^j_0(x/t) \quad(x\ne0).
\]
$d\mu^j_0(x/t)$ 是 $\omega\mapsto t\omega$ 下的推前。流谱没有零原子，因为 [输运幂次](scaling.md) 式 (4) 中的零原子将给 $M_2(t)$ 至少二次增长。它的对称性由全迹平稳及空间平移求和得到。第二个测度的余弦差积分是
\[
 \int(1-\cos(ux))d\tau_t(x)
 =\frac{M_2(ut)}{2t^{4/3}}.
\]
故两族测度的同一余弦差积分当 $R,t\to+\infty$ 时均趋于 $D_*|u|^{4/3}/2$，并在全线由 $C|u|^{4/3}$ 控制。流谱情形在小时间另用 $M_2(s)\le C s^2$，这由流谱有限直接得到。

下面用 Fourier 反演给出需要的 Tauber 型步骤。对任一光滑偶测试 $f$，紧支且离开零，用反演式中的 $\cos(ux)-1$ 代替 $\cos(ux)$，因 $f(0)=0$。绝对交换和取极限由上述全线界及 $\widehat f$ 的衰减保证。于是两个测度都在离零紧集上依稀收敛到
\[
 d\sigma(x)=\frac{D_*}{4I}|x|^{-7/3}dx ,
\]
因为后者具有所需余弦差积分。局部质量界可以直接对非负光滑上包络应用同一计算。对任一上述测度 $\nu$，把 $u$ 在 $[0,1/L]$ 上均匀平均，利用 $1-\operatorname{sinc}(x/L)\asymp\min(1,(x/L)^2)$，得到
\[
 \nu\{|x|>L\}\le C L^{-4/3},\qquad
 \int_{|x|\le L}x^2d\nu\le C L^{2/3}.
\]
故第一族在 $|x|>1$ 上的质量也收敛，第二族在 $0<|x|\le1$ 上的 $x^2/4$ 积分也收敛。直接代入 $\sigma$ 给出 (3)。

[快度波形](wave.md) 式 (4a) 的变号证明和 [辅助相位](tilt.md) 式 (7)–(8) 也独立排除零常数。

## 联合趋零的频带

还有一个与 (3) 同常数的逐动量推论。记 $q(k)=|1-e^{ik}|$，$\mu_k^j$ 为动量 $k$ 处的流谱。对任意动量 $k$ 及 $w>0$ 有
\[
 \nu_k\{|\omega|>w\}\le C\min(1,q(k)^2 w^{-4/3}).
 \tag{5a}
\]
而 $w\downarrow0$、$0<|k|=o(w^{2/3})$ 时有
\[
 \boxed{\begin{aligned}
 \nu_k\{|\omega|>w\}&\sim\frac{3D_*}{8I}q(k)^2 w^{-4/3},\\
 \mu_k^j([-w,w])&\sim\frac{3D_*}{16I}w^{2/3}.
 \end{aligned}}
 \tag{5b}
\]
由 (1)，当 $t$ 大且 $|k|t^{2/3}\le1$，有 $1-F(k,t)\le C q(k)^2 t^{4/3}$。其余大时间直接用 $1-F\le2$，有界时间用微观二阶矩。故全时间都可用 $C q(k)^2|t|^{4/3}$ 控制，对 $t\in[0,1/w]$ 取平均即得 (5a)。对每个非零 $k$ 定义
\[
 d\sigma_{k,w}(x)=w^{4/3}q(k)^{-2}d\nu_k(wx).
\]
其余弦差积分一致受 $C|u|^{4/3}$ 控制。取 $N=w^{-2/3}, p=Nk\to0$，由 (1) 此积分趋于 $D_*|u|^{4/3}/2$。沿用上一节的反演和截断，得到第一条等价式。对 $|x|\le1$ 积分 $x^2/4$，用 $\omega^2d\nu_k=4q(k)^2d\mu_k^j$ 得第二条。特别地，$k\to0$ 时 (1) 给 $\omega/|k|^{3/2}$ 在 $\nu_k$ 下逐动量弱收敛到 $\mathcal L_*$，由 (5a) 任意小于 $4/3$ 的非负阶绝对矩也收敛。

## 唯一尺度

题定 $\widehat f_{\rm KPZ}(p)=1-p^2/2+o(p^2)$。若 [时间极限](limit.md) 式 (8) 成立，(2) 强制 $a=\sqrt{D_*}$。因此原题精确等价于
\[
 \boxed{\displaystyle
 \mathcal F(p)=\widehat f_{\rm KPZ}(\sqrt{D_*}\,p)
 \quad\text{对每个 }p\in\mathbb R.}
 \tag{6}
\]
另有一个只涉及两个常数的必要检验。将 [时间极限](limit.md) 式 (9) 的正常数记作 $d_1$，则 (6) 蕴含 $d_1/\sqrt{D_*}=\int |u| f_{\rm KPZ}(u)du$，由 $\int_{\mathbb R}(1-\cos(up))/(\pi p^2)\,dp=|u|$ 即得。这里方差极限和一阶权重极限都另行证明，不是用未受控的空间尾在原题弱极限中代入多项式。单独通过常数检验仍不足以推出函数等式。
