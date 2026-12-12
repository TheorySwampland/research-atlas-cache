# 两组反向转动的磁源

以下为候选推导。有限零场自由铁磁 Ising 图的输入只有多变量 Lee–Yang 与实源 GHS。下界另用 09 端的[任意相位磁化下界](../../../20261211-ising-c4-09/coefficient/minimum.md)。不需要首根以前、支持分离或虚部同号。

## 磁化与磁荷

令 $Q(z)$ 为非负线性组合的站磁化，$L=DQ(0)$ 为正线性泛函。也可以是题定原格或任一实际磁切线的远端磁荷，这时 $L(h)=\int h$。令
$$
        H(f)=Q(f)-DQ(f)[f],\qquad D(f)=L(f)-Q(f).
$$
$D,H$ 的自变量取实非负源。设 $0<\theta<\pi/2$，$c=\cos\theta$，$s=\sin\theta$，$t=\tan\theta$。任给实源 $h\ge0$、$|v|\le t h$，令 $f=h/c$，$w=v/s$。则
$$
 \boxed{\quad
       Q(h)\le \Re Q(h+\mathrm i v)
             \le c\big[Q(f)+2t^2 H(f)\big].
        \quad}                                                       \tag{1}
$$
尤其 $0<t\le1/2$ 时
$$
     (1-4t^2) D(h)\ \le\ L(h)-\Re Q(h+\mathrm i v)\ \le\ D(h).      \tag{2}
$$
并有下节 (5) 中比 (1) 更强的界，$t=1/2$ 时仍能保留一份五阶损失。

## 一变元正实部表示

写 $f_\pm=(f\pm w)/2\ge0$，置
$$
          F(z)=Q(z f_+ + z^{-1}f_-),\qquad \Re z>0.
$$
$z$ 及 $z^{-1}$ 同有正实部。Lee–Yang 给出 $F$ 全纯且实部非负，实轴取实值。零源坐标先加共同严格正源再取极限，分母由 Hurwitz 处理，正实轴的配分严格正。按[正实部表示 (2)](../../../20261211-conformal-locality/choice/magnetic/odd.md)的圆盘证明，对共轭点配对，得到 $F$ 是
$$
               P_u(z)=\frac{(1+u)z}{z^2+u},\qquad 0\le u\le\infty
$$
的正混合，端点核为 $1/z$ 与 $z$，总质量 $Q(f)$。这里不需要在虚轴上延拓。具体地，把 $z=(1+\zeta)/(1-\zeta)$ 代入，取圆周测度 $\Re F((1+r e^{\mathrm i x})/(1-r e^{\mathrm i x}))\,dx/(2\pi)$ 在 $r\uparrow1$ 时的任一弱极限，用圆盘 Poisson 公式及中心虚部为零恢复全函数。共轭平均后的核就是上式，$u=\cot^2(x/2)$。

把混合推前到 $\lambda=4u/(1+u)^2\in[0,1]$，记作 $\nu$。在单位圆上取实部、在正半轴取偶部，分别有
$$
  \frac{\Re F(e^{\mathrm i\theta})}{c}
             =\int\frac{d\nu(\lambda)}{1-\lambda s^2},\qquad
  \frac{F(e^r)+F(e^{-r})}{2\cosh r}
             =\int\frac{d\nu(\lambda)}{1+\lambda\sinh^2 r}.           \tag{3}
$$
第二式在零点求导两次给出
$$
      2\int \lambda\,d\nu
            =H(f)-D^2 Q(f)[w,w]
            \le H(f)-D^2 Q(f)[f,f].                                \tag{4}
$$
这里 $D^2Q$ 表示 Hessian，与损失函数 $D$ 无关。最后一步由 $|w|\le f$ 和 GHS 的逐项非正性。至此只用一次混合矩。

另取同向射线 $Q(z f)=\int z/(1+x z^2)\,d\mu_f(x)$，$x\ge0$，总质量 $L(f)$，由同一表示及 $Q(0)=0$、$Q'(0)=L$ 得到。于是 $H(f)=2\int x/(1+x)^2\,d\mu_f$，(4) 右端为 $8\int x/(1+x)^3\,d\mu_f$。用 $\lambda s^2/(1-\lambda s^2)\le t^2\lambda$ 得
$$
 \begin{aligned}
 \frac{\Re Q(h+\mathrm i v)}c
       &\le Q(f)+4t^2\int\frac{x}{(1+x)^3}\,d\mu_f(x)
          -2t^2\big(-D^2Q(f)[f_+,f_-]\big),\\
 \frac{L(h)-\Re Q(h+\mathrm i v)}c
       &\ge\int\frac{x}{1+x}\left(1-\frac{4t^2}{(1+x)^2}\right)d\mu_f(x)
          +2t^2\big(-D^2Q(f)[f_+,f_-]\big).                         \tag{5}
 \end{aligned}
$$
保留交叉项使用 $D^2 Q(f)[w,w]-D^2 Q(f)[f,f]=-4D^2 Q(f)[f_+,f_-]$。第一行给 (1) 上盖。第二行用 $cD(f)\ge D(h)$ 即得 (2) 下盖。其余方向均由 09 端的结果。

## 同向时的最优角

若 $v=t h$，直接用 $\mu_h$ 有
$$
   L(h)-\Re Q((1+\mathrm i t)h)=
        \int\frac{x(1-3t^2)+x^2(1+t^2)^2}
                   {1+2(1-t^2)x+(1+t^2)^2 x^2}\,d\mu_h(x).         \tag{6}
$$
因此直到 $t=1/\sqrt3$ 仍有损失非负。对更大的 $t$，单站 $Q(z)=\tanh z$ 在任意小的正实场上已反号。对 $|v|\le t h$ 的一般情形，(5) 尚未达到这个阈值。

## 极限

对固定原格有限支撑先按自由耗尽，再把远站磁化除以 $G(0,y)$ 送远得到磁荷。切线在固定非负有界紧支体窗上先按格胞积分，沿同一切线列传递。对分母使用上述两枚非负窗的双变量右半平面与 Hurwitz，对分子用[紧支磁荷](../../transport/charge.md)及[有号权估计](../../higher/signed.md)，亦见[远端磁响应](../../../20261211-conformal-locality/choice/magnetic/odd.md)。实轴导数由局部一致全纯收敛传递。所有步骤可直接重新应用 (3)–(6)，无需把混合测度逐个送极限。切线端保留这些磁荷极限与 GHS 输入的候选状态。
