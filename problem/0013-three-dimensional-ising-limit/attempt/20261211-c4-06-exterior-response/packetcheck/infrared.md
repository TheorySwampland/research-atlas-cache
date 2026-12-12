# 原始泄漏的低质量下界与角联络的严格代价

Lacia，ising-06。采用[换轴后大真长度的统一主项 (1)–(2)](far.md)、08 [真长度角方程 (3)](../../20261211-ising-c4-08-even-spectrum/residue/center.md#迹列和有限长度带)、[循环压缩 (1)–(2)](../../20261211-ising-c4-08-even-spectrum/ward/cyclic.md)及各自上游候选。本页处理低质量。08 [高质量带 (1)–(3)](../../20261211-ising-c4-08-even-spectrum/residue/band.md)处理另一端。这里不要求联络有普通向量代表，不需要从一个质量带的下极限提取极限主项。

## 结论

令 $N=N_1$，$U=\mathscr R(1)N$。用
$$
     d\gamma(M)=d\|\mathbf1_{\mathsf M\le M}N\|^2
               =d\|\mathbf1_{\mathsf M\le M}U\|^2
$$
表示普通质量谱。$T=iC$，$\mathcal V_A=\operatorname{Dom}(1+A)^{1/2}$，$Z=c/\lambda$，$c=\sigma d$，$\sigma=\sqrt{\pi/2}$。存在绝对常数 $a_0,C_0>0$，使对 $0<p\le1$，
$$
 \boxed{\quad
     \int\frac p{M^2+p^2}d\gamma(M)
            \ge \frac\pi2\|d\|^2+a_0\|Td\|_{\mathcal V_A^*}^2
                              -C_0 p\|d\|^2 .
       \quad}                                                       \tag{1}
$$
于是下极限若为 $\pi\|d\|^2/2$ 则 $Cd=0$。另有 $0<p\le1/2$ 时的下界
$$
 \boxed{\begin{aligned}
    \int\frac{d\gamma(M)}{\sqrt{M^2+p^2}}
          &\ge \Big(\|d\|^2+\frac{2a_0}{\pi}
                            \|Td\|_{\mathcal V_A^*}^2\Big)\log(1/p)
                             -C_1\|d\|^2,\\
    \gamma((0,p])&\ge c_1\frac{p}{1+\log(1/p)}\,\|d\|^2 .
 \end{aligned}}                                                       \tag{2}
$$
第一行是带平滑低端的反一次矩，不能直接把其门槛改成 $M>p$。第二行保留真正的低质量谱投影。

## 以显式径向波作测试

令 $H=1+\mathsf M^2$，$\mathcal V=\operatorname{Dom}H^{1/2}$，取
$$
       v_c(\lambda)=b(\lambda)c,\qquad
          b(\lambda)=\frac{1-(1+\lambda)e^{-\lambda}}{\lambda}.
$$
按[循环压缩](../../20261211-ising-c4-08-even-spectrum/ward/cyclic.md#压缩型)，在 $c$ 方向上 $H$ 的压缩型为 $1-\partial_\lambda^2+2/\lambda^2$。由 $b=O(\lambda)$ 于零端、$b=O(1/\lambda)$ 于长端及其显式导数，可用紧正长度窗在图中逼近。直接微分得
$$
   (1-\partial_\lambda^2+2/\lambda^2)b=\lambda^{-1},\qquad
      \|H^{1/2}v_c\|^2=\|c\|^2\int_0^\infty b(\lambda)
                            \frac{d\lambda}{\lambda}=\|c\|^2 .
$$
在正长度开轴上还有角型的反对偶等式
$$
                 H v_c=Z-2e^{-\lambda}T c/\lambda .                \tag{3}
$$
这是[质量差稿 (2) 的计算](../../20261211-ising-c4-08-even-spectrum/residue/phase.md#主项的严格代价)，只需 $(A-9/4)c=-3T c$ 和 $(1+\lambda\partial_\lambda)b=\lambda e^{-\lambda}$。特别不在零点分开定义右端两项。

写 $R=1/p$，$U_R=\mathscr R(R)N_R$。由真实伸缩 $U_R(\lambda)=R U(R\lambda)$，质量坐标为 $U_R(M)=U(M/R)$，故
$$
      \|H^{-1/2}U_R\|^2=\int\frac p{M^2+p^2}d\gamma(M).
$$
小端用 $\|U\|\le C\|d\|$，大端用[统一主项 (2)](far.md#主项)，得
$$
      \int_0^\infty \lambda\|U(\lambda)-Z(\lambda)\|_{\mathcal N}
                                    d\lambda\le C\|d\| .
$$
若有零长度空间，此处只用正长度限制。用 $|b(\lambda)|\le C\lambda$ 和 $R Z(R\lambda)=Z(\lambda)$ 得
$$
      |\langle v_c,U_R\rangle-\|c\|^2|
              \le C p\|d\|^2 .
$$
平方展开即有
$$
    \boxed{\quad
       \int\frac p{M^2+p^2}d\gamma(M)=\|c\|^2+
          \|U_R-Hv_c\|_{\mathcal V^*}^2+O(p\|d\|^2).
       \quad}                                                       \tag{4}
$$
这里 $Hv_c$ 理解为全图反对偶向量。

取一枚非负非零 $\chi\in C_c^\infty(1,2)$，用 $\chi(\lambda)y$ 作测试，$y\in\mathcal V_A$。其物理图范数至多 $C_\chi\|y\|_{\mathcal V_A}$，由[角铅笔 (1)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md#结论)或实窗极化可得。$U_R-Z$ 在此带的二次范数至多 $C\sqrt R(1+R)^3 e^{-R}\|d\|$，先对 $R\ge5$。由 (3) 和 $2\int\chi e^{-\lambda}d\lambda/\lambda>0$，对 $y$ 取上确界得
$$
        \|U_R-Hv_c\|_{\mathcal V^*}
            \ge c_2\|Tc\|_{\mathcal V_A^*}-C p\|d\| .
$$
其余固定段用 $\|Td\|_{\mathcal V_A^*}\lesssim\|d\|$，由 $d$ 的角方程及对角界即可。结合 (4) 得 (1)。

若沿一列 $p\downarrow0$ 达到所述首项，由 (4) 有 $U_{1/p}\to H v_c$ 于 $\mathcal V^*$。由 $Td=0$，$c$ 的固定角方向约化质量且作用为三半阶算子，见[正长度约化](../../20261211-ising-c4-08-even-spectrum/ward/trace.md#正长度上的微分与约化)。于是 $H v_c$ 是该方向上的常质量波。此处只需下界及等号蕴含，未主张有 $Td=0$ 就必在 (4) 取等。

## 反一次矩

将 (1) 中 $p$ 换成 $s$，乘 $ds/s$ 在 $[p,1]$ 积分。左端积分核
$$
      \frac{\arctan(1/M)-\arctan(p/M)}M
              \le \frac{\arctan(M/p)}M
              \le \frac{\pi/2}{\sqrt{M^2+p^2}}
$$
由 $0\le\theta\le\pi/2$ 时 $\theta\le(\pi/2)\sin\theta$ 得出。因而 (2) 首行成立。若 $d\ne0$，有 $\int_{(0,1)}M^{-1}d\gamma(M)=\infty$。

## 真正的质量投影

用紧时间的质量余弦传播。对 $L\ge5$，令 $z_L=\eta(\lambda/L)Z$，$\eta$ 为实光滑窗，在 $[0,1/2]$ 为零，在 $[1,\infty)$ 为一。它在 $\mathcal V$ 中，且 $\mathsf M^2z_L$ 作为图反对偶支在 $\lambda\le L$，因 $Z$ 在开轴上调和。故 $|t|\le L$ 时，
$$
         \mathbf1_{\lambda>2L}\cos(t\mathsf M)z_L
                                      =\mathbf1_{\lambda>2L} Z .
                                                                    \tag{5}
$$
确实 $\cos(t\mathsf M)-1=-\int_0^t(\sin(u\mathsf M)/\mathsf M)\mathsf M^2du$。用支在 $\lambda\ge2L+\epsilon$ 的普通向量作测试，正弦商把测试送入图且仍离源带有正距，由[有限传播](../../20261211-ising-c4-02-entropy/loss/threshold.md#热核给内部测试)及对时间积分可知。放开 $\epsilon$ 即得 (5)。

对 $U-z_L$，在 $\lambda\le L$ 的部分同样不贡献 (5) 左端的真长度带。在 $\lambda>L$ 的部分范数由 (2) 所引主项上盖控制。因此只要 $G$ 是支在 $[-L,L]$ 的偶概率测度的 Fourier 变换，就有
$$
        \|\mathbf1_{\lambda>2L}(G(\mathsf M)U-Z)\|
                         \le C (1+L)^3e^{-L}\|d\| .
$$
特别当 $L$ 超过一个绝对常数时，$\|G(\mathsf M)U\|^2\ge c\|d\|^2/L$。取
$$
        G(M)=\left(\frac{\sin(2M/p)}{2M/p}\right)^{2n},
                   \qquad L=4n/p .
$$
这是 $2n$ 份 $[-2/p,2/p]$ 上均匀概率卷积的变换。$|G|\le1$，在 $M>p$ 处至多 $2^{-2n}$。故
$$
        \gamma((0,p])\ge c\,p\|d\|^2/n-2^{-4n}\|U\|^2 .
$$
用 $\|U\|\le C\|d\|$，取 $n=\lceil C_2(1+\log(1/p))\rceil$，$C_2$ 充分大即得 (2) 第二行。此处使用无零质量的候选输入。以上界均未把低质量的谱密度假定为连续函数，也没有把结论推广到每一单枚非不变切线。
