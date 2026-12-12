# 远距量子互信息的幂次增益

沿用[两壳分解](split.md)的输入和记号。取 $S\ge2R$，写 $\varepsilon=R/S$，$q=g_X(S)/g_X(R)$，其中 $g_X(t)^2$ 是切线的轴距 $t$ 磁二点。滑动幂给 $c\varepsilon^\beta\le q\le C\varepsilon^\alpha$，$1/2<\alpha\le\beta<3/4$。另用[有号图样的首项][rank]和[偶融合][even]。在这些前件下，有一致的 $\delta>0$ 使

$$
       c q^2\ \le I(R,S)\le C q\,\varepsilon^\delta .
 \tag{1}
$$

将任一侧的代数限到翻号偶子代数时，有

$$
                        I_{\mathrm{even}}(R,S)\le C q^2\,\varepsilon^\delta .
 \tag{2}
$$

后式特别给出严格大于一次的半径比衰减。一般互信息的上界尚未达到 $O(q^2)$。

## 两端插入及态范数

仅需 $\varepsilon$ 充分小。改取内缓冲 $R<|x|<2R$，外缓冲 $S/2<|x|<S$，中间仍称 $r$。开壳分别取 $5R/4<a<3R/2$ 与 $5S/8<b<3S/4$，$a,b$ 见[前稿](split.md)。原 (4) 仍有 $L=O(1)$，因为每次分割只需固定数目的片。具体比较 $u$ 与外侧和 $y$ 与外侧时取尺度 $R$，比较 $v$ 与内侧和 $t$ 与内侧时取尺度 $S$。由此在扩大代数上有

$$
              \omega\le C\,\sigma_A\otimes\sigma_B .
 \tag{3}
$$

令 $\xi=(e,y,y')$，$\zeta=(f,t,t')$，分别是半径 $O(R)$ 内和半径 $\gtrsim S$ 外的经典记录。以 $\mu,\nu$ 为其边际，以 $1+k$ 记联合律对边际乘积的密度。由[前稿 (9)](split.md)及 $\Phi(1)=\Psi(1)=1$，写 $\omega_0=\omega_A\otimes\omega_B$，有

$$
          \omega-\omega_0=\int k(\xi,\zeta)\,\Phi_\xi\otimes\Psi_\zeta
                                           \,\mu(d\xi)\nu(d\zeta).
 \tag{4}
$$

右侧有明确的范数解释。对扩大代数 $\mathcal A\bar\otimes\mathcal B$ 中的 $Z$，在 $(e,f)$ 纤维用 $Z_{e,f}$ 对[前稿 (9)](split.md)的两对向量取矩阵元，再除原来两分母的乘积。此数绝对值至多 $C\|Z\|$，按经典记录积分后给正规泛函。因此把 $k$ 换成任意 $k_1$ 得到的泛函范数至多 $C\|k_1\|_{L^1(\mu\otimes\nu)}$。特别地 $\|\omega-\omega_0\|\le C q$。有限和乘积算子上的恒等式由正规性延拓，不须逐点为每个 $\xi$ 定义整个直积分代数上的态。

再乘中间记录 $r$ 的任意有界函数 $W$ 时同样有

$$
                 \omega(AWB)=E[\Phi_\xi(A)W\Psi_\zeta(B)] .
 \tag{5}
$$

因为 $W$ 在[前稿 (3)](split.md)逐纤维是标量。在一侧只取翻号偶代数时，可以把 (4) 的 $k$ 换成它在该侧的翻号偶部。事实上参考条件律随数据和场同时翻号等变，[前稿 (7)](split.md)取对数平均给出的两个向量亦然。偶部由[偶融合][even]在 $L^\infty$ 中以 $C q^2\varepsilon^{\eta_e}$ 控制，$\eta_e>0$。该比较先对原格非负乘积测试传到切线，随后用单调类，允许两端的片迹和体窗共同读取。若先在扩大代数对 $\omega$ 作单侧翻号平均得到 $\omega^+$，就有

$$
 \|\omega^+-\omega_0\|\le C q^2\varepsilon^{\eta_e},\qquad
 \omega^+\le C\,\sigma_A\otimes\sigma_B .
 \tag{6}
$$

后者可将 $\sigma_A,\sigma_B$ 换成各自的对称化，亦保持 (3)。$\omega^+$ 的边际不变。

## 一个态范数到熵的估计

设 $\rho$ 是实际双侧正规态，边际乘积为 $\omega_0$，且 $\rho\le C\,\sigma_A\otimes\sigma_B$。另有一态 $\tau$，满足

$$
      (1-a)\omega_0\le\tau\le(1+a)\omega_0,\qquad 0\le a\le1/2,
 \quad
      \|\rho-\tau\|\le h,\qquad\|\tau-\omega_0\|\le l.
$$

对 $0<h<1/2$，有

$$
                  D(\rho\Vert\omega_0)\le C'(al+h\log(e/h)).
 \tag{7}
$$

只需按[前稿](split.md)的递增逼近在两个有限维代数上证明。用密度矩阵记号，定义 $\chi=((1-h)\omega_A+h\sigma_A)\otimes((1-h)\omega_B+h\sigma_B)$。由乘积的链式法则，$D(\rho\Vert\omega_0)\le D(\rho\Vert\chi)$。$\rho,\tau$ 都受 $K\chi$ 支配，$K=C'h^{-2}$。在[前稿 (11)](split.md)中换第一变量，积分第一项只需在 $1$ 到 $K$ 上以 $h/t$ 上盖，第二项全程以 $\min(th,1)/t^2$ 上盖。因此

$$
              D(\rho\Vert\chi)\le D(\tau\Vert\chi)+C'h\log(e/h).
$$

由对数单调性，$D(\tau\Vert\chi)\le D(\tau\Vert\omega_0)-2\log(1-h)$。在 $\omega_0$ 的支持上，$\|\log\tau-\log\omega_0\|\le 2a$，故

$$
 D(\tau\Vert\omega_0)
 \le D(\tau\Vert\omega_0)+D(\omega_0\Vert\tau)
 =\operatorname{tr}[(\tau-\omega_0)(\log\tau-\log\omega_0)]\le2al.
$$

支持不满时，先加正则项作对数比较再极限。证毕。把 (7) 用于 (6)，取 $\tau=\omega_0$，吸收对数即得 (2)。

## 磁主项换成真空边际可控的泛函

令 $r_1=R\varepsilon^{-1/4}$，$r_2=S\varepsilon^{1/4}$，$q_1=g_X(r_1)/g_X(R)$，$q_2=g_X(S)/g_X(r_2)$。在中间平面环带分别取半径 $\asymp r_1,r_2$ 处的片迹读数 $W_1,W_2$，取各自尺度固定小倍数宽的光滑非负窗，按真实标准差除后对称截断并缩到 $[-1,1]$。在内侧 $u$ 和外侧 $v$ 分别于半径 $R/2,2S$ 处做同样构造得 $A_*,B_*$。这四个有界乘法都翻号奇。截断阈值可以固定，且有

$$
   c_*=\omega(A_*B_*)\asymp q,\qquad
   c_1=\omega(A_*W_1)\asymp q_1,\qquad
   c_2=\omega(W_2B_*)\asymp q_2 .
 \tag{8}
$$

未截断的式子由面核比较直接得到。截断误差由[两端图样比较][mix]对任意可积读数的协方差上盖控制，即两侧绝对一阶矩之积再乘相应的 $Cq_i$。Wick 界给统一小尾。于是测量 $A_*,B_*$ 并用 Pinsker 就有 (1) 的下界。

定义两个正规泛函

$$
       F(A)=\frac{\omega(AW_1)}{c_1},\qquad
       G(B)=\frac{\omega(W_2B)}{c_2}.
$$

它们自伴，消去单位，且

$$
 \|F\|+\|G\|\le C,\qquad
       -\omega_A/c_1\le F\le\omega_A/c_1,\qquad
       -\omega_B/c_2\le G\le\omega_B/c_2 .
 \tag{9}
$$

第一项用 (5)、有界插入及两端图样比较。后两项用 $W_i$ 与两端对易、$-1\le W_i\le1$。关键是

$$
                 \|\omega-\omega_0-c_* F\otimes G\|
                            \le C q\,\varepsilon^{\eta/4}
 \tag{10}
$$

对某个统一 $\eta>0$ 成立。以下说明该误差是双侧代数上的正规泛函范数，不限于单个乘积测试。


在经典律中把 $\xi$ 添上 $u$，$\zeta$ 添上 $v$。仍用 $\mu,\nu,k$ 记扩大后的两个边际和密度减一。(4) 右边不变，$A_*,B_*$ 现在也是各自记录上的普通函数。定义

$$
      f(\xi)=E[W_1\mid\xi]/c_1,\qquad
      g(\zeta)=E[W_2\mid\zeta]/c_2.
$$

由 (5)，按 $\mu,\nu$ 对 $f\Phi,g\Psi$ 的积分分别为 $F,G$。经典的秩一式给出

$$
                   \|k-c_*f\otimes g\|_\infty
                        \le Cq\,\varepsilon^{\eta/4}.
 \tag{11}
$$

具体取 $\xi,\zeta$ 的非负测试 $U,V$，各均值为一。[有号图样首项 (2)][rank]对任意内外侧读数给出秩一主项，误差至多半径比的 $\eta$ 次幂乘通常的 $Cq$ 和两端绝对一阶矩。用它展开

$$
       \operatorname{Cov}(U,V)c_1
                    -\operatorname{Cov}(A_*,V)E[U W_1].
$$

四个配对中 $U,A_*$ 都是同一内端泛函，$V,W_1$ 各有与之相配的外端泛函，所以首项抵消。各误差与另外一因子的乘积上盖为 $C q q_1\varepsilon^{\eta/4}$。这里 $V$ 的真实支撑在半径 $\gtrsim S$ 外，对它用大半径的误差。以同样方法展开

$$
       \operatorname{Cov}(A_*,V)c_2-c_*E[W_2 V],
$$

这次内端为 $A_*,W_2$，外端为 $V,B_*$，得上盖 $Cq q_2\varepsilon^{\eta/4}$。两个行列式都先在原格取固定支撑的有界连续柱函数证明，再传到极限。主项已经抵消，不需要单独传递原格泛函。$V$ 支撑无界时先穷尽。用 (8) 和 $|E[UW_1]|\le Cq_1$ 得到 (11) 对非负乘积测试的双向不等式。分别以可数生成族的条件期望逼近，得到密度的本质上确界结论。由 (4) 后的范数界即得 (10)。

最后取 $\tau=\omega_0+c_*F\otimes G$。由 (9)，态序绝对误差至多 $a\omega_0$，其中

$$
             a=\frac{c_*}{c_1c_2}
                   \le C\frac{g_X(r_2)}{g_X(r_1)}
                   \le C\varepsilon^{\alpha/2}.
$$

确实，正负两式可分别由 $(\omega_A\pm c_1F)\otimes(\omega_B\pm c_2G)$ 的同号或异号两项平均得到。故 $\varepsilon$ 小时 $\tau$ 为态。由 (9)、(10)，可取 $l=Cq$、$h=Cq\,\varepsilon^{\eta/4}$。用 (7) 于 $\rho=\omega$，取比 $\min(\alpha/2,\eta/4,\eta_e)$ 严格小的正指数吸收对数，即得 (1)。有界倍径用[前稿 (2)](split.md)及包含单调性。

[rank]: ../../20261211-tangent-uniqueness/higher/signed.md
[even]: ../../20261211-tangent-uniqueness/fk/fusion.md
[mix]: ../../20261211-tangent-uniqueness/fk/mixing.md
