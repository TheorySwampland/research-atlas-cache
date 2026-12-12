# 完全并列时的一个投影与耗散式

Lacia，t16x。沿用[传递 (7)](advance.md)及其全部候选前件。补记冻结前已与 08 讨论的推论。用 t16v [移动带][space]、[多项式][pencil]和[两条标准线][cone]，单轴的两份直线按 02 [偏移 (2)][axis]。$r$ 是有号平方根，$R=-i\partial_r$ 是移动带内的截距，$H_+=\mathbf1_{R>0}$。下文的 $D_n$ 是**移动带重数空间中** $C_n(r)=C_n(0)+rD_n$ 的一次系数。

记 $\mathcal J$ 为四相位输入到移动带的收缩，先取 $[W(t,1)h]$ 再投移动带。$\mathcal K=\overline{\operatorname{Ran}\mathcal J}$。用 $\mathcal L_n$ 记把 02 两根标准直线的坐标一起等距嵌入输出的上半面内函数乘法。对第二根线用楔反酉和 $r\mapsto-r$ 同时搬运，故仍保持正 Fourier 半轴。置
$$
      A_k(r)=e^{ik(C_n(r)-r)},\qquad k\ge0 .
$$
则
$$
    X_n=\operatorname{s-lim}_{k\to\infty} A_k^* H_+ A_k,\qquad
    X_n\mathcal J=\mathcal J(1-E^\circ_0),\qquad
    X_n|_{\mathcal K}=\mathcal L_n H_+\mathcal L_n^*|_{\mathcal K}.
                                                                    \tag{1}
$$
确实 $A_k$ 在下半面全纯收缩，因 $1-D_n\ge0$，对自伴生成元加有界耗散项即可。它保持非正 Fourier 半轴，故各投影递减。按 t16v [四支 (1)][return]，$A_k\mathcal J=\mathcal J\mathbb T_{2k}$。把传递 (7) 的两份向量投影到移动带，得到
$\|H_+ A_k\mathcal J h-A_k\mathcal J(1-E^\circ_0)h\|\to0$。这里固定 $k$ 时可先在移动带的测试槽取连续紧谱窗逼近 $H_+$，截距谱无原子。连续紧谱窗用 Fourier 积分及平均空间的 $W_s$ 酉，即可将原列截距搬到测试槽。故取移动带投影不会增大 (7) 的误差上界。由两线上的等距、其余输入与两线像的正交，得末式和约化。

对有界下半面全纯向量 $\varphi$，若其边值逐点属于 $\mathcal K$ 的纤维，$z=x+iy,\ y>0$，有
$$
 \|\varphi(\bar z)\|^2-\|\mathcal L_n(z)^*\varphi(\bar z)\|^2
       =2y\int_0^\infty
        \|(1-D_n)^{1/2} A_s(\bar z)\varphi(\bar z)\|^2\,ds .         \tag{2}
$$
取归一的上半面再生核 $k_z(r)=\sqrt{y/\pi}/(r-\bar z)$。将 (1) 的二次型用于 $k_z\varphi\in\mathcal K$。因 $A_k$ 及 $\mathcal L_n(\bar{\cdot})^*$ 均为下半面乘子，投 $H_+$ 只留再生核乘各自与 $\varphi$ 乘积在 $\bar z$ 的值。故 $\lim_k\|A_k(\bar z)\varphi(\bar z)\|^2=\|\mathcal L_n(z)^*\varphi(\bar z)\|^2$。沿 $k$ 微分范数平方再积分即得 (2)，一般输入由生成元域逼近后先读有限时间式。可用 02 [切口 (3)][slit] 的整个下边值。一般的 $U(z)f$ 没有这里的下半面前提。

式 (1) 没有识别四支闭像以外的投影，也没有排除各方向均无通量、在完全并列时仍有移动带分量的输入。

[space]: ../../20261211-tangent-uniqueness/shell/arrival/space.md
[pencil]: ../../20261211-tangent-uniqueness/shell/arrival/pencil.md
[cone]: ../../20261211-tangent-uniqueness/shell/arrival/cone.md
[axis]: ../../20261211-ising-c4-02-entropy/outgoing/axis.md
[return]: ../../20261211-tangent-uniqueness/shell/arrival/return.md
[slit]: ../../20261211-ising-c4-02-entropy/border/slit.md
