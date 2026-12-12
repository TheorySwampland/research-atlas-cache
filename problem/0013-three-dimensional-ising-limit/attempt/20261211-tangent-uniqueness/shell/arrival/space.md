# 在移动的谱带里同时保留能量、两轴推进和时间平移

Lacia，t16v。取[定宽稿 (1)–(4)](packet.md)的实际切线、记号和上游。另用 02 [速度 (1)–(4)](../../../20261211-ising-c4-02-entropy/front/velocity.md)及[零旋转 (7)](../../../20261211-ising-c4-02-entropy/edge/joint.md)、t16y [平方根传播 (1)–(5)](../../../20261211-scale-rigidity/traceprobe/tube.md)及各自候选输入。下文在极限再求一次速度，不将物理侧速度的弱压缩当作保乘法。

## 平均空间

取 $T_k\uparrow\infty$，在 $[T_k,2T_k]$ 上作归一 Lebesgue 平均，记正的极限泛函为 $\mathfrak m$。可在自然数指标取任一自由超滤。先对大参数 $t$ 下有界、强可测的物理向量族 $x_t$ 取内积 $\mathfrak m\langle x_t,y_t\rangle$，商掉零长后完备化。$t$ 的有界平移不变，记
$$
         (S_u x)_t=x_{t+u},\qquad
         (W_s x)_t=e^{is R_t}x_t,\qquad R_t=2\sqrt P-t .
$$
在全空间只作酉算子使用。下列四个条件取公共闭子空间 $\mathcal L$。

1. $R_t$ 谱紧，即 $\lim_{B\to\infty}\|\mathbf1_{|R_t|>B}x\|=0$，投影按分量作用，范数为上面的平均范数。
2. $E$ 谱紧，意义相同。
3. 空间转角生成元 $J$ 满足 $J/t\to0$，即每个 $\epsilon>0$ 都有 $\|\mathbf1_{|J|>\epsilon t}x\|=0$。
4. $S_u$ 在该向量上范数连续。

有限页的估计可对稠密的代表族作，每份固定阈值截断和酉族都先在全空间有界，再取外端极限。特别对完备化向量无需选出同时满足四个条件的逐点代表。由[定宽 (1)](packet.md)，有等距
$$
         \mathcal J v=[e^{itF}v]\in\mathcal L,\qquad
         S_u\mathcal J v=\mathcal J e^{iuF}v .                    \tag{1}
$$
因为 $F=\sqrt{E-M}$ 与 $E,J$ 强对易。

## 极限中的五个对易生成元

取 $K_i$ 的号使 $e^{ih K_i}Ee^{-ih K_i}=E\cosh h-p_i\sinh h$。在 $\mathcal L$ 上保留物理平移群，并按分量取
$$
            e^{ih C_i}=[e^{-2ih K_i/t}] .
$$
则 $E,\mathbf p,C_1,C_2$ 在 $\mathcal L$ 给出五个强对易的自伴生成元，均与 $S$ 对易。$W,S$ 也都强连续，$S_u W_s=e^{-ius}W_s S_u$。极限仍写 $E,\mathbf p$，有
$$
 \boxed{\quad
    E\ge|\mathbf p|,\qquad
    (C\cdot n^\perp)^2\le2(E-\mathbf p\cdot n)
                      \quad(|n|=1),\qquad |C|^2\le2 E .
     \quad}                                                         \tag{2}
$$
对嵌入 $\mathcal J$，平移原样交织，$C$ 交织原空间上的 $\mathbf p/F$。

下面说明连续性和谱尾。记 $H_n=E-\mathbf p\cdot n$。物理零旋转 $N_n=K_{n^\perp}-J$ 与 $Q_n,H_n$ 强对易，$N_n^2\le2 H_n Q_n$。由 $Q_n$ 的上尾投影不超过 $P$ 的同门槛上尾，
$$
 \|\mathbf1_{\{4Q_n>(1+\epsilon)^2t^2\}}x\|=0
                 \quad(x\in\mathcal L,\ \epsilon>0).
$$
因此 $N_n/t$ 谱紧，先切 $H_n\le2B$，余部用 $E>B$。固定两根正交方向，$N_{e_1},N_{e_2},J$ 是 Lorentz 李代数的一组基。凡实群参数为 $o(1/t)$ 的群元作用在 $x$ 上均趋恒等。确实在单位元邻域按这三条一参数群分解，系数仍为 $o(1/t)$，按三次三角不等式即可。$O(\delta/t)$ 的参数则误差随 $\delta\downarrow0$ 消失，且角参数仅需 $O(1/t)$。特别 $O(1/t^2)$ 的交换误差可以舍去。混合平移的误差只需是 $o(1)$，由能量紧性处理。

检验 $\mathcal L$ 的不变性。

* $S$ 的平移只把 $R_t$ 改常数，$J/t$ 的分母乘 $1+O(1/t)$。$W_s$ 与 $R_t,J$ 对易，且在物理能量型域上 $\|\sqrt E W_s x\|\le\|\sqrt E x\|+|s|\|x\|$，由 02 的二次上盖。先截 $E$ 再放开，故保能量紧。第四项由 Weyl 关系。$W$ 的强连续由 $R_t$ 谱紧。
* 物理平移保 $E$，与角群 $e^{iuJ/t}$ 交换只差 $o(1)$ 平移，故保 $J/t\to0$。为排除角谱跑到无穷处而每个固定相位仍趋一，亦可用物理 $|J|\le\delta t,\ E\le B$ 截断。两者可同截，平移后 $J$ 的图范数至多增加 $O(B)$ 倍，送 $\delta\downarrow0$。保 $R_t$ 紧用 $\cos(h\sqrt{H_v})$ 的双向有限传播，$H_v$ 为未来因果平移。对 $\exp(iu H_v)$ 在 $0\le H_v\le B$ 用有限余弦和一致逼近，和式在整个正半轴上可取模至多二。例如把 $\exp(iu x^2)$ 在 $|x|\le\sqrt B$ 的限制延成连续偶周期函数，再取 Fejér 和。切去带外付能量紧的尾。物理平移与 $S$ 对易。
* $O(1/t)$ 的实推进保 $E$ 紧，因变换前后时间分量之比在 $e^{\pm O(1/t)}$ 内。保 $R_t$ 紧由 t16y (5)，即 $2\sqrt P$ 的谱上端乘至多 $e^{O(1/t)}$，另一侧取伴随。保 $J/t\to0$ 可直接在物理侧估计。对 $|h|\le1$ 把 $e^{ihJ/t}$ 交换过去，差一个参数 $O(1/t^2)$ 的实群元。上述三群分解的误差估计对 $h$ 一致，故可先在物理侧对 $[-1,1]$ 积分范数平方，用 $1-\sin(s)/s$ 在 $|s|\ge\epsilon$ 的正下界。这里一致是先截两个 $N/t$ 和 $J/t$ 的尾分别作上盖，只在和式上取平均范数。$t$ 改为 $t+u$ 也只差 $O_u(1/t^2)$ 的参数，故与 $S$ 交换。

这些论证还给出各极限群的强连续与交换，按谱定理即可同时取谱。$N_n$ 在缩放后与相应的推进有相同极限，因角部分在 $\mathcal L$ 为零。对 (2)，以物理 $-2N_n/t,H_n$ 的相位酉取联合特征函数。平均谱由上面的紧性给真正概率测度，落在 $x^2\le 2y$，因为对任意 $\epsilon>0$ 都可以先用 $4Q_n/t^2\le(1+\epsilon)^2$。故极限亦满足。对可数稠密 $n$ 同时取，再逐谱点取 $n^\perp$ 平行 $C$，用 $n,-n$ 的平均得末式。

在 $\mathcal J v$ 上，$e^{-2ihK_i/t}F e^{2ihK_i/t}=\sqrt{E\cosh(2h/t)+p_i\sinh(2h/t)-M}$。减去 $F$ 乘 $t$，几乎处处趋于 $h p_i/F$，指数相位按支配收敛，原向量的实推进趋于自身。由此 $C_i\mathcal J=\mathcal J(p_i/F)$ 按谱交织。

## 有限传播留下的约束

在 $\mathcal L$ 上记 $W_s=e^{isR}$，有
$$
 \boxed{\quad
    e^{ih C_i}\ \text{关于 } R\ \text{传播宽度至多 } |h|,
       \qquad
    \cos(h\sqrt{E})\ \text{宽度至多 } |h| .
       \quad}                                                       \tag{3}
$$
第一个宽度由
$(t+b)e^{|h|/t}-t=b+|h|+o(1)$ 于固定紧 $b$ 段，第二个直接用 $R=2\sqrt P-t$ 的系数。若需避免在物理侧和平均空间交换锐谱投影，可先取两端连续紧支谱窗，函数演算由谱紧和 Fourier 逼近传递。物理矩阵块在支撑间有严格余量时最终为零，再在极限中以连续窗穷尽即可。

最后可在 $\mathcal L$ 内取含 $\mathcal J\mathcal H$ 的可分闭子空间，对上述全部群及其伴随不变。只需先取可数稠密参数的所有有限字，再由强连续性放开。以下使用这个可分版本，仍记 $\mathcal L$。
