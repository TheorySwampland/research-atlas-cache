# 一条零向迹在第二输入锥边的主项

ising-max-03，Lacia。任一题定实际切线 $X$，$K_X(1)=1$。用 02 [单磁输入 (1)–(3)][ward]（Git blob `86518e37783c`）、[无自旋限制首项 (1)][uniform]（`2442d899`）、[两端 (1)–(3)][both]（`c69ca9bab692`）、[振子单波 (1)–(4)][eigen]（`43c43c829aaa`），t16w [端点 (1)–(3)][slope] 及各自所列候选前件。只用真实的奇内部空间。保留全体输出重数，自旋不限。本文的 $Z$ 是**奇磁**低质量泛函，不是偶应力迹的调和波。

## 一次读数

写 $H=M^2,\ Q=\Lambda^2,\ L_R=\mathbf1_{\Lambda\le R}$。$J$ 是磁嵌入，$\Phi=J1$。取 $2ab=M^2+k^2$。$\mathcal U(z)$ 是 02 单磁输入稿 (2) 的迹，第一动量为 $\lambda n$，第二动量有类空虚度 $z=2b\lambda-M^2>0$。在每个正质量紧片按 $2b\lambda=M^2+z$ 代入，接触同该稿。因而
$$
 \begin{aligned}
       \mathcal U(z)&=
       \left(\tfrac12+\frac{2H}{H+z}\right)\Phi+
                     \tfrac14 (H+z)^2 Q U_z ,\\
       U_z&=J[(m^2+z)^{-1}],\qquad
       N(z)=\int \frac{d\rho_X(m)}{m^2+z}.
 \end{aligned}                                                       \tag{1}
$$
以下的热窗读数指先作质量正紧片的穷尽。$Q U_z$ 在普通空间，由磁热波长度带上盖及 $e^{-zt}$ 积分，故固定 $z>0$ 时热窗有强极限。质量端幂记 $h(u)=\sqrt{K_X(1/u)/u}$，上下指数 $0<\delta_-\le\delta_+<1/4$。取 02 统一首项的任意许可余幂 $\eta$。

令 $f$ 为实偶 Schwartz 窗。任取 $d>2+\delta_++\eta$，有普通范数极限
$$
 \boxed{\begin{aligned}
     (1+\Lambda)^{-d} f(M)\mathcal U(z)/N(z)
        &=\tfrac14(1+\Lambda)^{-d} f(M)H^2 Q Z+O_f(z^{\eta/2}),\\
     N(z)&\asymp h(\sqrt z)^2/z\ \gtrsim\ z^{-1+\delta_+}
                                     \qquad(0<z\le1).
 \end{aligned}}                                                       \tag{2}
$$
常数可对实际切线一致。右侧的先后顺序由下文长度权的连续延拓解释。左权也可换成 $e^{-Q}$。特别下列条件等价。

1. 这条切线的整场律伸缩协变。
2. 对某一枚 $t>0$ 有 $\displaystyle\liminf_{z\downarrow0}\|e^{-Q}e^{-tH}\mathcal U(z)\|/N(z)=0$。
3. 每个正质量紧区间 $I$ 都有 $\displaystyle\int_0^1\|\mathbf1_{M\in I}\mathcal U(z)\|^p dz<\infty$，其中可取 $p=1/(1-\delta_+)<4/3$。
4. 每个正质量紧区间 $I$ 都有 $\displaystyle\liminf_{z\downarrow0} \|\mathbf1_{M\in I}\mathcal U(z)\|/N(z)=0$。

若非固定，则存在同一枚实偶 $f$、同一枚有限长度普通向量 $v$ 使
$$
   \operatorname{supp} f\subset\{m:\ c\le|m|\le C\},
       \qquad
   \lim_{z\downarrow0}
          \frac{\langle v,f(M)\mathcal U(z)\rangle}{N(z)}\ne0 .       \tag{3}
$$
所以 3 的失效甚至由一枚固定的输出泛函见证，且对**全部**充分小虚度成立下盖。$\lambda$ 仍随输出质量和 $b$ 代入，不能改称在固定物理动量上的点值。

## 长度权的估计

磁质量累计 $\rho_X([0,u])\asymp h(u)^2$ 给 (2) 次行，用 $m\le\sqrt z$ 及其外二幂段求和。对任意 $R>0$，
$$
       \|L_R (U_z/N(z)-Z)\|
             \le C (R\sqrt z)^\eta / h(1/R).                         \tag{4}
$$
确实先取 $u=\sqrt z$ 上的低带，继而取 $u=2^j\sqrt z$ 的上半带。对每份波 $w=E_{\rm band}U_z$ 用两端稿 (2) 得
$$
       \|L_R(w-\langle\Phi,w\rangle Z)\|
           \le C (Ru)^\eta h(u)^2/(u^2 h(1/R)).
$$
这也覆盖 $Ru>1$，用该稿的延拓或普通项和首项分别界。按 $2\delta_++\eta<2$ 求和并除 $N(z)$ 即证 (4)。于是
$$
      \|(1+\Lambda)^{-d}Q(U_z/N(z)-Z)\|\le C z^{\eta/2},
      \qquad \|(1+\Lambda)^{-d} Q Z\|\le C.                         \tag{5}
$$
只需单位带及大端二幂段。

对 $\|w\|_{-d}=\|(1+\Lambda)^{-d} w\|$ 的完备化，偶 Schwartz 乘子 $g(M)$ 连续，范数受有限阶半范数控制。余弦 $\cos(sM)$ 在长度上有限传播，在正权 $d$ 上的上界为 $C_d(1+|s|)^d$。具体，输出 $\Lambda>l$ 的范数被输入 $\Lambda>(l-|s|)_+$ 的范数控制，$l\le|s|$ 时直接取全输入。对 $(1+l)^{2d}$ 的微分积分并加零端即可。对偶后用 Fourier 积分。这也给出复热窗在 $\Re t>0$ 的算子范数全纯性、实热窗在 $t\downarrow0$ 的一致有界和强趋恒等，后者先对普通向量用再稠密逼近。将 (5) 用于 $g(m)=f(m)(m^2+z)^2$，其与 $f(m)m^4$ 的差在 Schwartz 半范数为 $O_f(z)$。接触经 $f$ 后普通范数有界，除以 $N(z)$ 可略。得 (2) 首行。

## 判为整场固定

条件 2 及 (2) 给 $e^{-tH}H^2QZ=0$ 于负长度图，因 $e^{-Q}(1+\Lambda)^d$ 单射。对更大时间再乘热窗，故所有正时间为零，由上述全纯性。取有限长度、属于每阶 $H$ 域的 $v$，有 $H^2v$ 仍为有限长度，由有限传播的中心差商。于是
$$
      0=\langle Z,Q e^{-tH}H^2v\rangle
                   \longrightarrow \langle Z,QH^2v\rangle .
$$
强连续在正权图同样成立。02 振子单波稿 (2) 给出 1。

若 (3) 中每个测试的极限都为零，由 (2) 及有限长度测试的稠密性得所有上述 $f(M)H^2 QZ=0$。高质量端用 Schwartz 截断逼近 $m^4 e^{-tm^2}$。低端以固定偶光滑窗 $\chi(m/\epsilon)$ 截到 $|m|\le2\epsilon$，$\chi$ 在零邻域为一。若 $v$ 支在 $\Lambda\le R$，则
$$
    \left|\langle Z,Q H^2 e^{-tH}\chi(M/\epsilon)v\rangle\right|
        \le C_{t,R}\epsilon^4(1+\epsilon^{-1})^{2+\delta_+}\|v\|
            \longrightarrow0.
$$
这里把 $(m/\epsilon)^4 e^{-t m^2}\chi(m/\epsilon)$ 作为尺度 $\epsilon$ 的共同 Schwartz 窗。其余弦积分的各条时间 $s/\epsilon$ 只见 $R+|s|/\epsilon$ 以内的 $Z$，按长度增长求和。于是得到 2。这证明非固定必有 (3)。再按 (2) 次行，(3) 同时排除 3 和 4。反向，在固定切线有 02 振子单波稿末段的
$e^{-tH}\Phi=C_X t^{-\delta}e^{-Q/(4t)} Z$，$1/2+\delta$ 为该条维数。由热时间微分
$$
       Qe^{-tH}\Phi=4\delta t e^{-tH}\Phi-4t^2 H e^{-tH}\Phi .
$$
乘 $e^{-zt}$ 积分，代入 (1) 得 $\mathcal U(z)=(1/2+\delta)\Phi$，故三种界均成立。

## 只用单磁输出的限制

只以 $v_t=e^{-tH}\Phi$ 为输出，首项为
$$
        \lim_{z\downarrow0}\langle v_t,\mathcal U(z)\rangle/N(z)
         =\frac14\,\overline{\partial_t^2\langle Z,Q v_t\rangle}
         =\partial_t^2(t A_X(t)).                                   \tag{6}
$$
由 $v_t$ 的任意次长度权及同样的热微分，或在 (2) 中用一半热窗。$A_X$ 是 t16w 端点稿的实斜率，随 $t$ 一致有界。故 (6) 对所有 $t$ 为零恰为 $A_X$ 常数。没有从这一标量条件推出整场固定。条件 2 要求的是**整份输出**。若所有实际切线逐条满足 2 或 3，方可接 02 [全格距及混合矩][family]。本页未建立临界可积性。

[ward]: ../../20261211-ising-c4-02-entropy/front/magnetic.md
[uniform]: ../../20261211-ising-c4-02-entropy/glancing/uniform.md
[both]: ../../20261211-ising-c4-02-entropy/glancing/liouville.md
[eigen]: ../../20261211-ising-c4-02-entropy/glancing/eigen.md
[slope]: ../../20261211-conformal-locality/light/slope.md
[family]: ../../20261211-ising-c4-02-entropy/glancing/family.md
