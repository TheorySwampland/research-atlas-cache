# 半球二阶响应

这是有限球路线的代数核心。下述计算先在固定迹、有限 Gibbs 核完成，再指出要传到连续场论的组合。没有假定区域熵沿整条 RG 流收敛到固定点的角熵。

## 符号

$\ell$ 是 dS 边界半径，$r=\ell\operatorname{sech}t$ 是球帽的物理半径，$D=\partial_{\log\ell}$。$\mathcal D_\ell(r)$ 是待比较的 null 相对熵（允许另加与 $r$ 成正比的一项）。写 $\Pi f=f(0^+)+f''(0^+)$ 作用于 $t$。若 $\mathcal D_\ell$ 关于 $r$ 凸且在 $0$ 取零，则

$$
\Pi\left[\mathcal D_\ell(\ell\operatorname{sech}t)\right]
=\mathcal D_\ell(\ell)-\ell\mathcal D'_\ell(\ell^-)\leq 0.
$$

此处只用弦斜率。结果与加减任何周长项无关。无需求导整条流的红外展开。以下 $W(\ell)$ 指流与 UV 相减的实 $-\log Z$。

取单位 $S^3$ 坐标 $h=du^2/(1-u^2)+u^2d\tau^2+(1-u^2)d\varphi^2$，$0\leq u\leq 1$。本节 $u$ 是角坐标，与[几何计算](geometry.md)中的 $\cosh t$ 不同。$X=u\cos\tau$ 是嵌入坐标。保时反射的球面 Möbius 变换把半球映成帽，拉回的边界度规为

$$
e^{2\sigma_t}h,\qquad \sigma_t=-\log(\cosh t+X\sinh t).
$$

其固定切口在 $\tau=0$，$\dot\sigma_0=-X$，$\ddot\sigma_0=X^2-1$。$j(t)=e^{-2t}\operatorname{sech}t$。

## 有限核引理

设 $\tau$ 的周期是 $2\pi$，迹 $\operatorname{Tr}$ 固定。$K_t(\tau)$ 含周期因子，角核为

$$
T_t=\mathcal{T}\exp\left[-\int_0^{2\pi}K_t(\tau)\frac{d\tau}{2\pi}\right],
\qquad \rho_t=T_t/\operatorname{Tr}T_t,\qquad K_0=K,\quad \rho=\rho_0.
$$

先假设有限维，$K$ Hermitian，$K_t(2\pi-\tau)=K_t(\tau)^\dagger$。在 $t=0$ 的一阶变分取 $\dot K_0(\tau)=-V\cos\tau$。设

$$
\ddot K_0(\tau)=B\cos^2\tau-A,\qquad
\langle A\rangle=DW,\qquad
\operatorname{Tr}T_t=\operatorname{Tr}T_0 .
$$

形式由无导数 Weyl spurion 给出。对一般带导数响应，此段的真正需要是 $\langle\ddot K_0(0)\rangle=DW+C_1$ 与下文所列的相同一阶角核。容许有限阶角导数时，见[协变 lapse 推导](sphere.md#带角向导数的开核引理)，局部二阶响应的频率导数也会进入结果。记号

$$
C_n=\int_0^{2\pi}\frac{d\tau}{2\pi}\cos(n\tau)
\langle V(\tau)V(0)\rangle_c,\quad
V(\tau)=e^{\tau K/(2\pi)}V e^{-\tau K/(2\pi)}
$$

表示参考热态的连通量。固定迹条件的二阶导数给
$\langle B\rangle/2-\langle A\rangle=C_1/2$，故 $\langle\ddot K_0(0)\rangle=DW+C_1$。

在 $\rho$ 的特征基令 $p_m>0$、$\omega_{mn}=(K_m-K_n)/(2\pi)$，$L(p,q)=(p-q)/(\log p-\log q)$ 在对角连续延拓。以 $\overline V=V-\langle V\rangle$ 定义非负谱权

$$
dw=\sum_{m,n}L(p_m,p_n)|\overline V_{mn}|^2\,\delta_{\omega_{mn}} .
$$

一阶 Duhamel 积分逐项给

$$
\dot\rho_{mn}=L(p_m,p_n)\frac{\omega_{mn}^2}{1+\omega_{mn}^2}\overline V_{mn},
\qquad
C_1=\operatorname{Tr}\dot\rho V=\int\frac{\omega^2}{1+\omega^2}dw .
$$

对角与简并块的零频响应均为零。$D_{\mathrm{rel}}(\rho_t\Vert\rho)$ 的二阶导数为 $\sum_{mn}|\dot\rho_{mn}|^2/L(p_m,p_n)$，这是矩阵对数的 Fréchet 导数公式。因此

$$
\begin{aligned}
&\left.\partial_t^2\left[
\langle K_t(0)-K\rangle_{\rho_t}
+D_{\mathrm{rel}}(\rho_t\Vert\rho)\right]\right|_0\\
&= DW+C_1-2C_1+\int\frac{\omega^4}{(1+\omega^2)^2}dw
= DW-Q,\qquad Q=\int\frac{\omega^2}{(1+\omega^2)^2}dw.
\end{aligned}
$$

这一步只有固定有限球内的二阶导数。对同一中心固定的加权迹，各块的对数均值配上同一权重仍成立。

## 与类光比较的接口

若 $\rho_t$ 为原球帽态在同一切口的表示，零阶的未归一角核给出球振幅，且全能量满足[边界几何](geometry.md)给出的相对开角 Ward 等式，则有

$$
\mathcal D_\ell(\ell\operatorname{sech} t)
= W-\frac{j(t)}3 DW+\langle K_t(0)-K\rangle_{\rho_t}
 +D_{\mathrm{rel}}(\rho_t\Vert\rho)+b(\ell)\operatorname{sech}t .
\tag{1}
$$

确切的代数来自 $-S(\rho_t)=D_{\mathrm{rel}}(\rho_t\Vert\rho)-\langle K\rangle_{\rho_t}-\log\operatorname{Tr}T_0$，以及 null 生成元减去瞬时开角生成元的相对期望为 $-j(t)DW/3$ 加周长。UV 的相同式相减。物理上 (1) 只需成立到 $\Pi$ 零模和二阶小量。由于 $\Pi j=4$，推得

$$
\Pi\mathcal D_\ell=W-\tfrac13DW-Q.
\tag{2}
$$

独立一阶检验是 $\langle V\rangle=(2/3)DW$，恰好抵消 $j'(0)DW/3$ 的线性效应。这里 $2/3$ 为 $u$ 对 $2u\,du$ 的均值。

## 光滑源转化

取边界尺度源的连通二点 $G$，在单位球归一化，使常数插入 $A_0=\iint G$，一次谐波插入 $A_1=4\iint X G X$，并使 $C_1=A_1/2$。若接触项为无导数局部二阶响应 $B_0$，则

$$
D^2W=\langle B_0\rangle-A_0,\qquad
0=-\tfrac34 DW+\tfrac14\langle B_0\rangle-\tfrac14 A_1.
$$

后一个式子是球面 Möbius 变换方向的二阶 Ward 等式。消去 $B_0$ 后，$3DW-D^2W=A_0-A_1$。一般的二阶接触项应放入同一个分布延拓，不能只在其中一个通道里去除。于是

$$
\boxed{\quad
\Pi\mathcal D_\ell
=(1-D)(1-D/3)W+\mathcal R,\qquad
\mathcal R=\frac{A_0-A_1}{3}-Q.
\quad}
\tag{3}
$$

单位球上单个正质量 Green 分量 $G=(-\Delta+\lambda)^{-1}$ 给出 $A_i=2\pi^2/(\lambda+i(i+2))$，$Q=2\pi^2/(\lambda+3)^2$，所以 $\mathcal R=6\pi^2/(\lambda(\lambda+3)^2)>0$。一般球反射正核分解和同一延拓的处理另见谱核推导。维数不小于 $5/2$ 时，裸 $Q$ 可发散，(3) 的有意义对象是联合消去局部项的 $\mathcal R$。

## 极限

设 $s=\log\ell$，减去固定局部项后 $W(e^s)=a e^{3s}+b e^s+F_{\mathrm{IR}}-F_{\mathrm{UV}}+o(1)$。若 (3) 的左侧非正而 $\mathcal R\geq0$，则 $P W=(1-\partial_s)(1-\partial_s/3)W\leq0$。此结论即便仅在分布意义成立也够用。取非负、单位积分的紧支光滑试验函数 $\chi(s-S)$，将两个导数分部积分移到 $\chi$，两个局部幂次项严格消失。$S\to\infty$ 给 $F_{\mathrm{IR}}-F_{\mathrm{UV}}\leq0$。高阶几何多项式在此极限消失。若存在对数跑动的局部反项，须先由同一方案给出其在等式两侧的配对。

此处的 $P$ 已见[Santoni 与 Scardino 的球自由能工作](https://arxiv.org/abs/2603.09799)。待证结论只把 $P W$ 与 UV 比较。即使 $P W$ 在中间下降后回升，仍可满足这个单侧界。

[实时变分](pulse.md)采用下界，可避免在熵项上交换求导与去正则。若直接传递 (3)，[球谐插值](harmonic.md)给出控制高阶接触多项式的单侧版本。

## 尚待论证

* [de Sitter 的熵不等式](https://arxiv.org/abs/2411.08961)需要推广到 dS 切片的固定 AdS 体与三维边界，且消掉周长时保持方向。
* (1) 要求把原 UV 理论的开角源变分及 Lorentzian null 演化与同一缝合联系。固定块代数不足以保证这一点。带墙面与法向源的修正须逐项核对。
* 连续极限必须保留二阶组合。单项裸相对熵或两点函数不够，尤其不能将一个裸 $Q$ 与另一个具有导数接触的 $A_0-A_1$ 相减。
