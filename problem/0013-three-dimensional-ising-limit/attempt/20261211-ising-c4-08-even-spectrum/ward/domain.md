# 抛物线的法向半阶估计

本页和[远盖](cap.md)、[差的消去](equality.md)是对[有界测度](measure.md)的加强尝试，均为候选。只假设此前的有界结论及所列前提。取 $p(y)=y^2$，取 [algebra (1)](algebra.md) 的增广网。定义
$$
        Q=H_p=b(Y^2+h),\qquad Q_*=b(Y^2+\kappa),\qquad
                       L=Q-Q_*=b(h-\kappa).
$$
三者在同一强交换谱演算中为非负算子，在 $\ker b$ 上取零。记 $q(\xi)=\|\sqrt Q\,\xi\|^2$，$q_*$、$a(\xi)$ 类似，$a$ 仍为法向平移生成元。$E=a+b$ 与能量只差常数。目标是在不知道 $Q$ 会怎样混合质量时估计 $\sqrt a\,L$。

## 仿射群估计

若 $P\ge0$ 且 $e^{isB}P e^{-isB}=e^sP$，$U=e^{-itP}$，$t\ge0$，则任取 $m>0$，
$$
       \|B_+^m U\xi\|\le C_m(\|\xi\|+\|B_+^m\xi\|).                  \tag{1}
$$
这里 $B_+=\max(B,0)$。事实上 $e^{isB} U e^{-isB}=e^{-it e^s P}$ 在 $-\pi<\Im s<0$ 有收缩延拓。先在两个有界 $B$ 谱带间识别延拓，在 $\Im s=-1$ 评价得
$$
    \|\mathbf1_{B>r}U\mathbf1_{B\le r/2}\|\le e^{-r/2}\quad(r>0)
$$
并由穷尽去掉带的外端。将此项与 $\|\mathbf1_{B>r/2}\xi\|$ 的平方上盖按 $r^{2m-1}dr$ 积分即得。

若 $\xi\in\operatorname{Dom}|B|^{1/2}$，在允许 $-\infty$ 的意义下，
$$
     \langle U\xi,B U\xi\rangle=\langle \xi,B\xi\rangle-t\|\sqrt P\,\xi\|^2
                                                       \qquad (t>0). \tag{2}
$$
为证明，$B$ 的半阶域由 $\int_{|s|<1}\|(e^{isB}-I)\xi\|^2 ds/s^2<\infty$ 刻画，直接按谱积分。对 $U\xi$，将 $U$ 移至外面后，差向量是
$$
  e^{-it(e^s-1)P}(e^{isB}-I)\xi
                         +(e^{-it(e^s-1)P}-I)\xi .
$$
第二项的同一积分有限当且仅当 $\xi\in\operatorname{Dom}\sqrt P$，由 $s\mapsto t(e^s-1)$ 换元。若不有限，(1) 排除 $B$ 正半部发散，故左端为 $-\infty$。有限时，对 $\langle U\xi,e^{isB}U\xi\rangle$ 在零点求导，两个增量的乘积为 $o(|s|)$，因有限一阶绝对谱矩给每个差向量的范数均为 $o(\sqrt{|s|})$。这给 (2)。同一半阶积分证明，当 $e^{isB}a e^{-isB}=e^{-s}a$ 时，$e^{\pm i\delta a}$ 将同时在 $|B|,a$ 半阶域的向量保持在 $|B|$ 半阶域内，有限的期望按相应符号平移。

## 紧局域向量的 $Q$ 域

若 $\xi\in K(W_{\alpha p})$，$\alpha>0$，且 $\xi\in\operatorname{Dom}B^m$，正整数 $m$，则
$$
     \|Q^m\xi\|\le C_{\alpha,m}(\|\xi\|+\|B^m\xi\|).                    \tag{3}
$$
令 $f=e^{-i\alpha Q}\xi\in K(W)$。由 Tomita 公式 $\|e^{-\pi B}f\|=\|f\|$，负 $B$ 的所有阶受控。正半轴用 (1)，故 $\|f\|_{B^m}$ 也受 (3) 右边控制。在 $Q>0$ 上用 $\log Q$ 与 $B$ 的 Weyl 表示，$Q=e^s$，$B=-i\partial_s$，允许任意重数。对单位区间 $I=[j,j+1]$ 按乘积导数，
$$
  \alpha e^j\|\xi\|_{L^2(I)}\le\|f'\|_{L^2(I)}+\|\xi'\|_{L^2(I)} .
$$
两函数在 $I$ 的 $L^2$ 范数相同。右侧分别用
$\|v'\|_{L^2(I)}\le C_m\|v\|_{L^2(I)}^{1-1/m}\|v\|_{H^m(I)}^{1/m}$，由单位区间的有界延拓和 Fourier 插值即得，Hilbert 值也成立。约去公共因子再取 $m$ 次幂，各区间平方求和即得 (3)。

特别是任一右楔紧局域、Poincaré 群光滑的有界 Hermitian 算子 $A$，其 $A\Omega$ 在全部 $Q$ 幂域中。$aA\Omega$ 是同类向量的虚数倍，因为可以对平移后的 $A$ 求导，保留严格的定位余量。左楔也成立，由 $J_W$ 反射。

还需
$$
              V=\operatorname{Dom}\sqrt Q\cap\operatorname{Dom}\sqrt a
                  \text{ 在 }\operatorname{Dom}\sqrt Q
                  \text{ 的图范数中稠密}.                            \tag{4}
$$
取 $\xi$ 在 $\sqrt Q$ 域内，固定 $\alpha>0$。先以推进高斯卷积平滑 $e^{-i\alpha Q}\xi$。卷积在 $\sqrt Q$ 的图范数中近似原向量，因推进对该范数的放大至多为 $1+e^{|s|/2}$。平滑后在 $e^{-\pi B}$ 域中，故可拆成 $K(W)+iK(W)$。乘回 $e^{i\alpha Q}$ 后得 $K(W_{\alpha p})+iK(W_{\alpha p})$ 中的图逼近。对这两个实部件用同一小的实紧支推进卷积，和仍在图范数中近似，分别落在 $K(W_{\alpha p/2})$ 且推进光滑。此处不要求拆分前的两个实部件各在 $\sqrt Q$ 域中。再把卷积前每一实部件按 Hilbert 范数以 $W_{\alpha p}$ 内紧局域的有界 Hermitian 算子真空向量逼近，由 [algebra (1)](algebra.md) 的内部生成和有界强星逼近可做。对这些紧局域算子先以充分小的群卷积取得平移光滑性且保留定位，再作原固定的推进卷积。差在 $K(W_{\alpha p/2})$ 中，$B$ 图范数收敛，故由 (3) 在 $\sqrt Q$ 图范数收敛。所得逼近均在 $V$ 中。

## 法向平移的型估计

记 $U_\delta=e^{i\delta a}$。对 $t>0$、$2|\delta|t<1$，有
$$
       q(U_\delta\xi)\le\frac{q(\xi)}{1-2|\delta|t}
                               +\frac{|\delta|}{t}a(\xi),\qquad \xi\in V . \tag{5}
$$
$q_*$ 也有同一估计。先看 $\delta>0$。若 $f\ge0$ 且 $\sqrt f$ 是一阶 Lipschitz 常数至多一，则
$$
      \mathcal L_\delta(t f)\le \frac{t}{1-2\delta t} f .
$$
用 $\sqrt{f(z)}\le\sqrt{f(y)}+|z-y|$ 后在距离上取上确界即得。于是 $W_{t f/(1-2\delta t)}$ 沿 $u$ 平移 $-\delta$ 落在 $W_{t f}$ 内。取 $f=p$，在 $U_{-\delta}\xi$ 上比较两个正规化模对数 $S$。先令 $\xi\in V\cap\operatorname{Dom}|B|^{1/2}$。较小者的期望为 $\langle\xi,B\xi\rangle-tq(\xi)/(1-2\delta t)$。较大者由 (2) 是
$$
       \langle\xi,B\xi\rangle+\delta a(\xi)-t q(U_{-\delta}\xi).
$$
即使预先不知末项有限，模对数序仍适用。两端 $S$ 的正半轴期望均有限，由 (1) 和前述半阶平移性质。先把对数的预解积分截到 $[\epsilon,R]$ 比较，再按谱变量大于、小于一分别作单调极限即可。因此末项有限且得到负号版本。以 $J_W$ 反射获正号。用小推进卷积在 $V$ 图范数中逼近，按闭型下半连续性延至 $V$。对 $q_*$ 则先取 $f_j(y)=y^2/(1+y^2/j)$，$\sqrt{f_j}$ 的 Lipschitz 常数至多一。上述论证适用于 $H_{f_j}$，按[测度 (1)–(2)](measure.md) 单调极限为 $Q_*$，故证。

特别 $U_\delta$ 保持 $V$ 且在 $V$ 上强连续，因 (5) 与闭性给 $q(U_\delta\xi)\to q(\xi)$，再用弱收敛和范数收敛。对大 $|\delta|$ 可取 $t=1/(4|\delta|)$ 获至多多项式的图范数界。

若 $\xi,\psi\in V$，对 (5) 交换 $\xi,U_\delta\xi$ 后再用 (5) 代入，得 $q(U_\delta\,\cdot\,)-q$ 两侧按型受
$$
       |\delta|\left(\frac{2t}{1-2|\delta|t}q+
                \frac{1}{t(1-2|\delta|t)}a\right)
$$
控制。极化的交叉上界为两份右边二次型的几何均值，$q_*$ 同样可用此上盖。因此对 $q-q_*$ 的差商，取 $\delta\to0$ 后对 $t$ 优化，得到常数乘
$$
       \sqrt{a(\xi)q(\psi)}+\sqrt{q(\xi)a(\psi)}.                    \tag{6}
$$
例如 $t^2\sqrt{q(\xi)q(\psi)}$ 与 $\sqrt{a(\xi)a(\psi)}$ 同阶时得到此式，零值用极限。

## 半阶交换子

若 $\psi\in V\cap\operatorname{Dom}L$，$a\psi$ 存在且在 $V\cap\operatorname{Dom}L$，$L\psi\in\operatorname{Dom}\sqrt Q$，则
$$
 \boxed{\quad
  \|\sqrt a\,L\psi\|
    \le C\left(\sqrt{q(\psi)}
       +\sqrt{\|L\psi\|\,\|La\psi\|}
       +(q(L\psi)a(\psi))^{1/4}\right).\quad}                         \tag{7}
$$
先取 $\xi\in V\cap\operatorname{Dom}a$，将 (6) 用于 $(\xi,\psi)$。$U_\delta\psi$ 在 $V$ 范数中可微，因 $U_\delta\psi-\psi=\int_0^\delta i U_s a\psi\,ds$。把第一槽的差商与 $L\psi$ 配对，另一槽的差商用 $V$ 拓扑，得
$$
 |\langle a\xi,L\psi\rangle|
  \le \|\xi\|\|La\psi\|
             +C\big(\sqrt{a(\xi)q(\psi)}+\sqrt{q(\xi)a(\psi)}\big).    \tag{8}
$$
不能直接以 $L\psi$ 作 $\xi$。置 $R_m=(1-i a/m)^{-1}$。对 $\zeta\in V$，$\eta=R_m\zeta\in V$，由 $U_\delta$ 的 Laplace 平均及 (5) 即得，并有 $a\eta\in V$。对 $q$ 自身的差商用 (6) 的同一估计，于是
$$
 \begin{aligned}
 q(\eta)
   &\le |q(\eta,\zeta)|+m^{-1}|\Im q(\eta,a\eta)|\\
   &\le \sqrt{q(\eta)}
                 \left(\sqrt{q(\zeta)}+C m^{-1}\sqrt{a(\eta)}\right).
 \end{aligned}
$$
因 $\sqrt{a(\eta)}\le C\sqrt m\|\zeta\|$，得到
$\sqrt{q(R_m\zeta)}\le\sqrt{q(\zeta)}+C m^{-1/2}\|\zeta\|$。$R_m^*$ 也成立。由 (4) 此界延到整个 $\sqrt Q$ 域。故可在 (8) 取 $\xi=R_m^*R_m L\psi$。左端为 $X_m^2=\|\sqrt a R_m L\psi\|^2$，而 $\sqrt{a(\xi)}\le X_m$。解二次不等式再令 $m\to\infty$ 即得 (7)。

这同时证明紧局域群光滑的 $A\Omega$ 满足 $L A\Omega\in\operatorname{Dom}\sqrt a$，由 (3) 控制 (7) 的所有输入。另一种所需应用是对不紧局域的[远盖分块](cap.md)使用 (7)。
