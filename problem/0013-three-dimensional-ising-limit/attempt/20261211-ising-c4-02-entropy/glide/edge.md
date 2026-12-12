# 双磁端点的自旋质量边界

Lacia，`ising-02`。本页只处理三维最近邻单位耦合、精确临界、零场无限体积自由态的 Comparator C。取一枚实际磁切线，采用[端点自旋稿 (1)–(7)](../front/mode.md)及其候选前提。无须假设该切线的尺度律，也不用轨道平均。以下沿用其 $b,b_h,D_R,M,S,L_v,A_v,c_{\eta,f},\chi$，记
$$
 r_+=\sup_{(y,z)\in\operatorname{supp}\eta}(z-y),\qquad
 d_v=-L_v=\frac{2MS}{v^2+M^2}.
$$
设 $0<\gamma<1$，$H=R^\gamma$。取任意 $d_0>0$ 和 $0<\delta\le1$，令
$$
 P_{R,\delta}=\mathbf1_{\{d_R\ge d_0,\ 2S/M\ge r_++\delta\}} .
$$
仅在正质量上读右侧，$M=0$ 在第一条件下无贡献。

## 结论

存在 $C,c,p>0$，对任意 $N>0$ 都有
$$
 \boxed{\quad
 \sup_{R\le v\le2R}
 \|P_{R,\delta}D_R^{-1} b_{\chi(H\,\cdot)}(v)\|
 \le C R^p e^{-c\delta^2 H}+C_N R^{-N}.
 \quad}                                                       \tag{1}
$$
常数不依赖 $R\ge2,\delta$。允许取 $\delta=R^{-\gamma/2}\log R$。换成任意全多项式小的目标误差，也可固定充分大的常数 $C'$，取 $\delta=C'\sqrt{(\log R)/H}$。条件 $d_R\ge d_0$ 使估计同时覆盖 $M/R$ 很小和很大的带。

若 $d_0\le\inf(-\operatorname{supp} f)$，则 $E_v=\mathbf1_{\operatorname{supp} f}(L_v)$ 落在 $d_R\ge d_0$。取 $\delta=R^{-\gamma/2}\log R$，由 (1) 和[端点自旋稿 (2)、(6)](../front/mode.md) 得
$$
 \boxed{\quad
 \int W(t)
 \langle b_{\chi(H\,\cdot)}(Rt),\mathbf1_{\{2S/M<r_++\delta\}} A_{Rt}\rangle\,dt
       =c_{\eta,f}+O(R^{\theta-1/2}).
 \quad}                                                       \tag{2}
$$
因此若 $c_{\eta,f}\ne0$，该稿 (7) 的正下界在 $E_{Rt}$ 再乘 $\mathbf1_{\{2S/M<r_++\delta\}}$ 后仍成立。令 $v=Rt$，保留带满足
$$
   \frac{v^2}{v^2+M^2}<1-\frac{d_v}{r_++\delta},\qquad
   \frac Mv>\sqrt{\frac{d_v}{r_++\delta-d_v}} .                   \tag{3}
$$
即内段位置越接近远端，允许的质量比下限越大。对每个固定内段位置仍有可行的质量带，尤其 (1) 未排除 $2S/M=r$。未证明 C。

## 整函数与换轴

写 $B_R(q)=D_R^{-1}b(q)$。由[端点自旋稿 (4)](../front/mode.md)，实轴上 $\|B_R(t)\|\le C(R+|t|)^\theta$。作为实轴 Fourier 变换的原分布，其支撑在 $[0,r_+]$。因而 $B_R$ 有整延拓，且某个固定整数 $p$ 给出
$$
        \|B_R(q)\|\le C(R+|q|)^p e^{r_+(\Im q)_+}.                 \tag{4}
$$
具体地，将原分布作用于 $e^{-iq\ell}$ 乘紧支光滑截断，截断在 $[0,r_+]$ 的邻域为一，整性来自任意固定截断。为作估计令 $T=R+|q|$，将截断两侧收至 $2/T$ 内，$n$ 阶导数界为 $C_nT^n$。所乘测试的 Fourier 变换模长由 $C e^{r_+(\Im q)_+}\min(1,T^2/t^2)$ 控制。与 $(R+|t|)^\theta$ 积分即得 (4)，例如可取 $p=2$。

令 $\mathfrak r$ 是[完整向量稿](../balance/vector.md)的横反射，换 $S$ 为 $-S$ 且保持 $M$。由[零位移换轴](../../20261211-conformal-locality/shellflux/shift.md#换回正向适配标架)，写 $P=P_{R,\delta}$，在上半平面有
$$
          PB_R(q)=P\left(\frac{q-iM}{q+iM}\right)^S
                              \mathfrak r B_R(q).                 \tag{5}
$$
先加正紧质量及有限自旋投影。实轴换轴式逐点成立，乘子于实轴附近全纯，故由唯一性得到上半面等式。因 $S>0$ 上该乘子在上半面模至多一，去投影仍得 (5)。无需将正负阶波分解为内部位置概率上的 Hilbert 向量。

## 穿过实轴的衰减

当 $h=\Im q\ge0$，逐自旋 $j>0$ 有
$$
 \left|\frac{q-iM}{q+iM}\right|^j
      \le\exp\left(-\frac{2Mj}{M^2+|q|^2}h\right) .
$$
这由 $\operatorname{arctanh} u\ge u$ 用于 $u=2Mh/(M^2+|q|^2)$ 即得。对 $P$ 中的谱点，
$$
 \frac{M^2+|q|^2}{2Mj}
 \le \frac1{r_++\delta}+\frac{|q|^2}{d_0 R^2}.
$$
取充分小的固定 $a>0$，使 $|q|\le4a\sqrt\delta R$ 时右边至多 $1/(r_++\delta/2)$。这一步保留了整个正质量范围。设 $l=a\sqrt\delta R$，由 (4)、(5) 及下半面的原上盖，
$$
    \|PB_R(q)\|\le C R^p e^{-(\delta/2)(\Im q)_+}
                                  \qquad (|q|\le4l).
$$
在每个实 $|x|\le l$ 处取半径 $l$ 的**整圆**，对任意单位向量测试后的标量全纯函数用对数次均值式再取上确界，得
$$
           \|PB_R(x)\|\le C R^p e^{-\delta l/(2\pi)} .              \tag{6}
$$
此处使用整延拓到下半面，单凭上半面一个点的指数衰减不能得到 (6)。

在下半面 $C^{-1}R^{-p}(1+iq/R)^{-p} PB_R(q)$ 范数至多一，常数取大后在 $[-l,l]$ 上至多 $e^{-\delta l/(2\pi)}$。对单位测试的对数模作下半面两常数估计即可。在 $q=x-iH$，$|x|\le3R$，该区间的调和测度
$$
    \frac1\pi\int_{-l}^l\frac{H\,dt}{(x-t)^2+H^2}
                           \ge c\,lH/R^2 .
$$
所以
$$
       \|PB_R(x-iH)\|\le C R^p e^{-c\delta^2 H}\quad (|x|\le3R).  \tag{7}
$$

置 $g(u)=e^u\chi(u)$，是固定光滑紧支函数。由 $e^{-i(v-iH)\ell}g(H\ell)=e^{-iv\ell}\chi(H\ell)$，有
$$
       PD_R^{-1} b_{\chi(H\,\cdot)}(v)
          =\int\widehat g(s) PB_R(v-Hs-iH)\,\frac{ds}{2\pi}.
$$
在 $|s|\le R/H$ 用 (7)，外尾用 (4) 下半面部分与 $\widehat g$ 迅降，得到 (1)。这一步只在移过的直线上取值，没有把 (7) 传到实边界的 $v$ 点。
