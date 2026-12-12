# 两快度矩形与算子束的直接变换

端名 `atlas-98`，Lacia，2026-12-11。本次纸面推导，待独立复核。这里把 [矩形展开](affine.md) 与 [Wold 算子束](wold.md) 直接相连。让两个边长变量的 Laplace 参数相等，得到一个正测度的 Stieltjes 变换。小矩形的首项确定该辅助谱在无穷远的尾常数，临界的复参数则保留原题的整个极限律。

## 两套坐标

按 [Wold 算子束](wold.md) 式 (13) 的方向取
\[
 f=\tfrac12(\delta_0+\delta_1),\qquad b(0)=1,\quad b(1)=-1,\qquad
 F=\tfrac12(p_0+p_1),\quad G=\tfrac12(p_0-p_1).
\]
写 $\mathsf A=\mathsf A_b$、$\mathsf B=\mathsf B_b$、$L(p)=\mathsf B+p\mathsf A$、$u=\mathsf A e$，则
$\|u\|=1$，$\mathsf B e=0$，$\langle e,u\rangle=0$。令
\[
 H_y(p)=\langle e,e^{iyL(p)}e\rangle
       =\mathbb E_{\mathfrak m}[e^{iyG}\mid F=p].
\]
$F$ 的边缘是 $dp/(2\pi p^2)$，写 $p$ 表示 $F$ 的值。由 [正权条件矩](entropy.md) 式 (11)，给定 $F=p$ 时 $G$ 的一、二阶矩为零和 $p^2$。

用 [两快度矩形](axial-rectangle.md) 式 (1) 中的真实核，先按下式延拓到实边长参数，
\[
 K(s,t)=\int(1-e^{-is p_1})(1-e^{it p_0})\,d\mathfrak m,\qquad
 x=s-t,\qquad y=s+t.
 \tag{1}
\]
这里第一条边的快度是一，第二条为零。由共同反号对称，$K$ 实且 $K(-s,-t)=K(s,t)$。由 [正向词正交](wold.md) 式 (6)，$st\le0$ 时 $K=0$。增量的平方范数分别为 $|s|,|t|$，故 $K$ 连续且 $|K(s,t)|\le\sqrt{|st|}$。令
\[
 B_y(x)=K\big((y+x)/2,(y-x)/2\big),
\]
则 $B_y$ 支撑于 $[-|y|,|y|]$。

## 直接 Fourier 公式

对所有实 $y$ 和复 $p$ 有
\[
 \boxed{\displaystyle
 H_y(p)=\cos(yp)+p^2\int_{-|y|}^{|y|}e^{ixp} B_y(x)\,dx.}
 \tag{2}
\]
事实上 $s p_1-t p_0=xF-yG$，故 $K$ 的乘积项带 $e^{-ixF+iyG}$。先对实 $p$ 计算。将实部用三个余弦差展开，扣去纯 $xF$ 对应的项，得
\[
 B_y(x)=\frac{|s|+|t|-|x|}{2}
       +\int_{\mathbb R}e^{-ixp}\,[H_y(p)-1]\,\frac{dp}{2\pi p^2}.
\]
在取条件期望前只需对余弦差积分，它们都可积。取条件期望后，因 $\mathbb E[G\mid F=p]=0$，
$|H_y(p)-1|\le y^2p^2/2$。所以末项复积分绝对收敛，并由反号对称为实数。第一项是 $(|y|-|x|)_+/2$，其取正号的 Fourier 变换为 $(1-\cos(yp))/p^2$。因此
\[
 B_y(x)=\int_{\mathbb R}e^{-ixp}
      \frac{H_y(p)-\cos(yp)}{p^2}\,\frac{dp}{2\pi}.
\]
两侧的 Fourier 对都可积，商在零点连续延拓，由反演得 (2)。左边的 $H_y$ 是整函数，增长界为 $e^{|y|\,|\operatorname{Im}p|}$，见 [Wold 算子束](wold.md) 式 (9)，故 (2) 延到复平面。

对 $y\ge0$ 取 (2) 中零点二阶系数。由 $L(p)e=pu$ 和自伴谱演算，
\[
 H_y(p)-1
   =-p^2\int_0^y (y-v)\langle u,e^{ivL(p)}u\rangle\,dv
 \qquad (p\in\mathbb R).
\]
故
\[
 \boxed{\displaystyle
 \int_{-y}^y B_y(x)dx
 =\frac{y^2}{2}-\int_0^y(y-v)\langle u,e^{iv\mathsf B}u\rangle dv .}
 \tag{3}
\]
左边实值，右侧被积相关连续，故对所有实 $v$ 有 $\langle u,e^{iv\mathsf B}u\rangle$ 为实。于是 $\mathsf B$ 关于 $u$ 的谱概率 $\mu_u$ 对称。式 (3) 也可将末项写成
$\int (1-\cos(y\omega))\,d\mu_u(\omega)/\omega^2$，在零点取 $y^2/2$。

## 双 Laplace 变换

取 $\operatorname{Re}\lambda,\operatorname{Re}\mu>0$，令
\[
 Q(\lambda,\mu)=\lambda\mu\int_0^\infty\!\int_0^\infty
          e^{-\lambda s-\mu t}K(s,t)\,ds\,dt,\qquad
 \nu=\frac{\lambda+\mu}{2},\qquad \eta=\frac{\lambda-\mu}{2}.
\]
当 $\eta\ne0$ 时，
\[
 \boxed{\displaystyle
 Q(\lambda,\mu)=\frac{1}{2\eta^2}
 \left[\nu-\lambda\mu\,
 \left\langle e,(\nu I-i\mathsf B+\eta\mathsf A)^{-1}e\right\rangle\right].}
 \tag{4}
\]
当 $\lambda=\mu=r>0$ 时，
\[
 \boxed{\displaystyle
 Q(r,r)=\frac12\left[\frac1r-
          \langle u,(r I-i\mathsf B)^{-1}u\rangle\right]
       =\frac1{2r}\int_{\mathbb R}
         \frac{\omega^2}{r^2+\omega^2}\,d\mu_u(\omega).}
 \tag{5}
\]
确实 $ds\,dt=dx\,dy/2$，指数为 $e^{-\nu y-\eta x}$，所以在 (2) 取 $p=i\eta$。有 $\operatorname{Re}\nu>|\operatorname{Re}\eta|$，因而 $e^{iyL(i\eta)}$ 的范数至多 $e^{y|\operatorname{Re}\eta|}$，群的 Laplace 积分给 (4) 的预解式。另一个标量积分为
$\int_0^\infty e^{-\nu y}\cosh(\eta y)dy=\nu/(\lambda\mu)$。两项相减即得 (4)。同参数直接对 (3) 作 Laplace 积分，使用对称性得 (5)。在这些步骤中 $K$ 的增长界及算子群界分别保证交换合法。

## 从小矩形求辅助谱的高频尾

[矩形展开](affine.md) 式 (1) 取 $M=2$。在 $0\le s,t\le1$ 上有
\[
 K(s,t)=st-\tfrac12 st(s+t)+O((s+t)^4).
\]
因为零阶项是 $(1-e^{-s})(1-e^{-t})$，其余保留项的两个指标都至少为一，故乘积至少四次。展开余项为 $O(t^4)$。由 $|K|\le\sqrt{st}$，当 $r\to\infty$ 时，单位方形之外的 Laplace 贡献指数小。因此
\[
 Q(r,r)=r^{-2}-2r^{-3}+O(r^{-4}),\qquad
 \int \frac{\omega^2}{r^2+\omega^2}d\mu_u
    =2r^{-1}-4r^{-2}+O(r^{-3}).
 \tag{6}
\]
特别地，辅助算子谱的带外尾概率满足
\[
 \boxed{\displaystyle
 \lim_{R\to\infty}R\,\mu_u\{|\omega|>R\}=\frac4\pi .}
 \tag{7}
\]

给出从 (6) 到 (7) 的正测度论证。将 $\mu_u$ 按 $x=|\omega|/R$ 推前，乘以 $R x^2/(1+x^2)$ 后记作 $\nu_R$，视为紧空间 $[0,\infty]$ 上的测度。由 (6) 它的总质量趋于二，且对每个 $t>0$，
\[
 \int \frac{1+x^2}{t^2+x^2}d\nu_R(x)\longrightarrow 2/t .
\]
这些连续测试唯一确定弱极限。事实上令 $z=1/(1+x^2)$，它们变成 $1/(1+(t^2-1)z)$，在 $t^2=1$ 附近展开即可读出 $[0,1]$ 上的全部矩。直接积分可知极限为 $4\,dx/(\pi(1+x^2))$，不带端点原子。最后用有界测试 $\mathbf1_{\{x>1\}}(1+x^2)/x^2$，其唯一间断点无极限质量，得 (7)。此处未对矩形展开的余项求导，也没有把 (6) 当作 $\mathsf B$ 的幂矩展开。

$\mu_u$ 是固定两原子方向的辅助算子谱，和 [时间极限](limit.md) 的 $\mathcal L_*$ 不同。由 (7) 它的绝对矩在阶数一即发散，而它在零频的渐近见 [Wold 算子束](wold.md) 式 (32)。

## 保留完整剖面的复参数

对任意实 $q$，当 $r\downarrow0$ 时有
\[
 \boxed{\displaystyle
 2r\, Q\big(r-i r^{2/3}q,\ r+i r^{2/3}q\big)
 =\int_{\mathbb R}\frac{d\mathcal L_*(v)}{1+|q|^3v^2}
    +O_K(r^{\theta/18}),\qquad |q|\le K,}
 \tag{8}
\]
其中 $\theta=1/72000$。令 $\delta=r^{1/3}$，此时 $\nu=r$，$\eta=-i\delta^2 q$，(2) 的 Fourier 参数为 $p=\delta^2q$。对 $q\ne0$，由 (4) 及时间积分，
\[
 \begin{aligned}
 2r Q
 &=1-(q^2+\delta^2)\int_0^\infty e^{-t}
             \frac{1-H_{t\delta^{-3}}(\delta^2q)}{q^2}\,dt .
 \end{aligned}
\]
右端在零点取连续延拓。由 [联合束比较](wold.md) 式 (34)–(36)，其中的商与
$(1-\mathcal F(qt^{2/3}))/q^2$ 之差至多
$C\delta^{\theta/6}t^{(4-\theta/6)/3}$，包括零点。极限商由 $Ct^{4/3}$ 控制，故右侧等于
$\int_0^\infty e^{-t}\mathcal F(q t^{2/3})dt+O_K(r^{\theta/18})$。
代入 $\mathcal F$ 的对称频率表示即可得到 (8)。

取 $q\ne0$，右侧主项再除以 $|q|^3$ 即为 $v^2$ 的概率律在 $|q|^{-3}$ 处的 Stieltjes 变换，故由对称性唯一确定 $\mathcal L_*$。原题等价于该主项对每个实 $q$ 等于
$\int_0^\infty e^{-t}\widehat f_{\rm KPZ}(\sqrt{D_*}\,q t^{2/3})dt$，也可固定 $q$ 的符号后改变其大小，直接用 Laplace 变换唯一性。小矩形的固定阶系数给出 (7)，尚未求出 (8) 的这个低频极限与题定函数的关系。
