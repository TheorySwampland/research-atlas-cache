# 小菱形真空向量对两枚热平移磁波的严格幂

本页研究每枚实际切线的尺度律问题，**不假设伸缩律**。采用 t13v 的[实时间磁场][field]和[楔半圈][wedge]、c4-08 的[远平面上盖 (5)][screen]，以及 t13s 的严格磁滑动幂、Wick 上盖。以下为条件推导，尚须复核楔的角延拓。目标是把只含一个局域真空向量的远端上盖推到它的两侧都有磁波的矩阵元。

## 结论

用 $(t,x,y)$ 表 $2+1$ 维实时间坐标，实时间平移为 $e^{itD}$，$D\ge0$。写 $\mathcal H=L^2(\pi)$，$\Omega=1$，$\pi$ 为真面迹律。令 $A$ 为自伴有界算子，属于以原点为中心、半径 $r$ 的因果菱形代数，或更一般地属于所有包含该闭菱形的楔代数。按[楔半圈稿 (4)–(5)][wedge]，后一交代数包含于半径 $2r$ 的圆盘代数，故两者的 $A\Omega$ 均属于[远平面稿][screen]的 $V_{5r}$。此处需同一算子属于各楔代数。令
$$
         V_h(y)=e^{-hD}X_0(y)\Omega,\qquad h>0,\quad y\in\mathbb R^2 ,
$$
其中 $X_0(y)$ 只按热平移后的磁点向量理解。其范数平方为 $K(2h)$，$K(s)=g(s)^2$ 为单位轴距规范的二点。下文空间二维向量也用粗体 $\mathbf y$ 表示。

取 $h_1,h_2>0$，$h=\min(h_1,h_2)\ge C_*r$，$\mathbf y_1,\mathbf y_2$ 任意。有
$$
      \left|\langle V_{h_1}(\mathbf y_1), A V_{h_2}(\mathbf y_2)\rangle\right|
                      \le C K(h)\|A\Omega\|.                       \tag{1}
$$
若再有 $E_\Omega A=0$、$A$ 翻号偶，且 $A\Omega$ 属于[远平面稿][screen]的相应半径局域实空间，则对该稿 (5) 的任一严格指数 $p>1$ 和任意 $1<q<p$，
$$
 \boxed{\quad
      \left|\langle V_{h_1}(\mathbf y_1), A V_{h_2}(\mathbf y_2)\rangle\right|
                 \le C_q K(h)(r/h)^q\|A\Omega\| .
 \quad}                                                            \tag{2}
$$
常数不依赖切线及两个空间位置。只须 $A$ 局域于半径 $O(r)$ 的圆盘代数即可，常数相应调整。重点在右端使用真空向量范数，允许算子范数任意大。

## 模四分之一处的真空项

设 $W$ 为包含菱形的左楔 $x<d-|t|$，$d\ge C_* r$。以 $\Delta_W$ 表真空模算子。无中心化要求时
$$
           \|\Delta_W^{1/4}A\Omega\|\le\|A\Omega\| ,
$$
由 Tomita 等式 $\|\Delta_W^{1/2}A\Omega\|=\|A^*\Omega\|$ 和谱 Cauchy。若 (2) 的前提成立，还有
$$
       \boxed{\quad
           \|\Delta_W^{1/4}A\Omega\|
                    \le C_p(r/d)^p\|A\Omega\| .
       \quad}                                                       \tag{3}
$$

为证，令 $W_0$ 是边在 $x=d_0=2r$ 的同向楔，$b=A\Omega$。记左楔向内的 boost 为 $B_0(z)$，约定 $B_0(i\theta)=\Delta_{W_0}^{\theta/(2\pi)}$。它在 $b$ 上有宽 $\pi$ 的闭条带延拓，两个边上为实 boost 作用于 $b$ 和 $b'=\Delta_{W_0}^{1/2} b$。$b'$ 是关于该边的楔反射作用于 $A^*\Omega$，由[楔半圈][wedge]是自伴元真空向量的空间反射、平移及共轭。它同样满足[远平面 (5)][screen]。也可直接用 $D$ 与空间反射、共轭及空间平移的交换。对所有 $u>0$，
$$
       \|e^{-uD}b\|+\|e^{-uD}b'\|\le C_p(r/u)^p\|b\|.
$$
小 $u$ 用收缩即可。设 $a=d-d_0$。实 boost 的能量在联合谱上至少为 $e^{-|s|}D$，故
$$
 \|e^{-aD}B_0(s)b\|+\|e^{-aD}B_0(s)b'\|
                    \le C_p(r/a)^p e^{p|s|}\|b\|.
$$
将 $e^{-aD}B_0(z)b$ 乘以 $\exp(z^2)$，两边界上界成为 $C'_p(r/a)^p\|b\|$，在中间闭带有界，三线得在 $i\pi/2$ 的同一阶上盖。

最后，沿左楔内部空间方向移动 $a$，在角 $\pi/2$ 时成为正虚时间 $ia$。因此
$$
       \|\Delta_W^{1/4} b\|
                  =\|e^{-aD}\Delta_{W_0}^{1/4} b\| .
$$
具体由两楔的平移共轭，先以 $-a e_x$ 移动 $b$，再用 $B_0(z)$。实线上移入的平移变成 $\Lambda_z(-a e_x)$，其虚部在 $0<\Im z<\pi$ 为正类时，作用是收缩。按[楔稿 (3)][wedge]同一解析延拓即得等式。因 $a\asymp d$，证得 (3)。

## 两枚磁点在楔的同侧

以下令 $\mathcal M$ 为右楔代数，边在 $x=d$，$\Delta=\Delta_{\mathcal M}=\Delta_W^{-1}$。取 $A=A^*\in\mathcal M'$。设两枚欧氏点的水平坐标到边的正距离为 $a_1,a_2$，正高度为 $h_1,h_2$，另一水平坐标任意。则
$$
  \left|\langle V_{h_1}(\mathbf y_1), A V_{h_2}(\mathbf y_2)\rangle\right|
       \le C K(\min(a_1,a_2,h_1,h_2))
                         \|\Delta_W^{1/4}A\Omega\| .                \tag{4}
$$
在此不要求菱形、中心化或翻号对称。

先设 $a_1<a_2$，对调两点可取共轭。写
$$
       R_j=\sqrt{a_j^2+h_j^2},\qquad
       \theta_j=\arctan(h_j/a_j),\qquad s_j=\theta_j/(2\pi).
$$
在右半面距楔边 $R_j$ 处取实磁窗乘法 $B_j$，另一个水平坐标为原值，窗非负、质量一，支撑充分小。实时间零面右楔的虚 boost $\Delta^{s_j}$ 将这枚窗转到欧氏角 $\theta_j$。所用公式为
$$
 \begin{split}
  \langle\Delta^{s_1} B_1\Omega, A\Delta^{s_2} B_2\Omega\rangle
    &=\langle\Delta^{-1/4}A^*\Omega,\,
               \Delta^{1/4-s_1} B_1\Delta^{s_1+s_2}B_2\Omega\rangle .
 \end{split}                                                       \tag{5}
$$
先取 $A$ 是实 boost 的整解析元，可用共轭的实 boost 沿实轴作高斯平均。若 $B_1,B_2$ 有界，先只写右式为
$$
            \langle\Delta^{-s_1}A^*\Omega,\,
                               B_1\Delta^{s_1+s_2}B_2\Omega\rangle .
$$
这由将 $\Delta^{s_1}$ 移到右侧，再将 $\Delta^{s_1} A\Delta^{-s_1}$ 与 $B_1$ 交换得到。对真实磁窗先作两次有界截断。固定 $B_1$ 的截断令 $B_2$ 恢复，由 $s_1+s_2<1/2$ 及 Tomita 等式可传递；再恢复 $B_1$，右侧的 $B_1\Delta^{s_1+s_2}B_2\Omega$ 在二次空间中收敛，因为转动的第二枚窗取正时间条件预测后有四阶矩，第一枚窗也有四阶矩。

现说明右式的正次幂可施加。$B_1\Delta^{s_1+s_2}B_2\Omega$ 是两枚窗在欧氏角 $0,\theta_1+\theta_2$ 的 OS 向量。再整体转过 $\gamma$，$0\le\gamma\le\pi/2-\theta_1$，两点正时间次序不变。事实上中心的高度差是
$$
           R_2\sin(\theta_1+\theta_2+\gamma)-R_1\sin\gamma .
$$
除以 $\cos\gamma$ 后对 $\tan\gamma$ 为仿射，两端的原高度差都严格正，末端为 $a_2-a_1$。故充分小的两窗也保持此序。照[楔半圈的前向管证明][wedge]，同时转动的 OS 向量是 $\Delta^{\gamma/(2\pi)}$ 的作用。具体地，按每个有序点对对复 boost 取值，首个虚时和相邻虚时间隙在开带都是正的，实部 boost 使它们仍在开正锥。实 boost 协变给沿水平线的二次范数不变，闭角区间的连续性可由面迹的体窗逼近、欧氏旋转及 Wick 上盖取得。对 boost 生成元的有界谱区间投影，再用一变量唯一性即识别正次幂。因而可以把 $\Delta^{1/4-s_1}$ 移到右边，得到 (5)。对一般自伴有界 $A$，取其高斯平均趋近恒等，$A\Omega,A^*\Omega$ 及相应的四分之一幂均收敛。

转到末端，两枚点的欧氏时间为 $a_1,a_2$，第一空间方向相对楔边为 $h_1,-h_2$。和两枚时间镜像组成的四点，所有间距均至少为 $\min(a_1,a_2,h_1,h_2)$ 的固定倍。Wick 上盖给第二槽范数至多 (4) 中的 $C K$。撤去窗宽时左侧两枚磁波在二次空间中各自收敛。最后用正时间向量的连续性允许 $a_1=a_2$，证明 (4)。

## 复空间圆盘与绝对值算子

现在用 $|A|$ 代入 (4)。它也在所有需要的楔代数内，且 $\||A|\Omega\|=\|A\Omega\|$。对真空磁波的前向管取值记为 $V(z)$，点 $z=(ih,\mathbf y)$ 给 $V_h(\mathbf y)$。利用谱锥和磁波协变，证明有绝对 $\epsilon>0$ 使
$$
  \langle V(ih,\mathbf y+i\mathbf v),\, |A| V(ih,\mathbf y+i\mathbf v)\rangle
       \le C K(h)\|A\Omega\|
       \qquad (|\mathbf v|\le\epsilon h,\ h\ge C_*r).             \tag{6}
$$

先将虚向量 $(h,\mathbf v)$ 用实 boost 变成 $(h',0)$。$h'\asymp h$，实空间位置变成 $\mathbf y'$，长度在 $|\mathbf y|$ 和 $2|\mathbf y|$ 之间，还出现实时间 $t'$，$|t'|\le 2\epsilon|\mathbf y|$。将实时间平移到局域算子上，此时算子区域包含于以某个实时间点为中心、半径 $2r$ 的菱形，该时间的绝对值至多 $2\epsilon|\mathbf y|$。所有真空范数不变。若 $|\mathbf y'|\ge h'/8$，取沿 $\mathbf y'$ 方向、边在距离 $|\mathbf y'|/2$ 的楔。小算子区域在左，波在右，故 (4) 和四分之一幂收缩给 (6)。

若 $|\mathbf y'|<h'/8$，在二维空间用全纯向量
$$
                 z\longmapsto V(ih',\mathbf y'+(z,iz)),
                        \qquad |z|\le h'/2 .
$$
它在闭盘的邻域有定义，因虚空间位移长度为 $|z|<h'$。在边界，实、虚空间位移互相垂直，各有长度 $h'/2$。用沿虚位移的实 boost 将虚方向变成纯虚时间 $\sqrt3 h'/2$，此 boost 的速度大小为 $1/2$。实位移方向 $n$ 不动，沿 $n$ 的实位置至少 $3h'/8$，产生的实时间绝对值小于 $h'/(8\sqrt3)$。在沿 $n$ 的坐标中取边在 $h'/4$ 的楔。只要 $\epsilon$ 充分小、$C_*$ 足够大，前次移动的算子经这次 boost 和实时间移位后仍严格在左楔。现在边界磁波离楔边至少 $h'/8$，(4) 给统一上盖。对 $|A|^{1/2}$ 作用后的向量应用圆盘均值与 Cauchy，中心也有相同上盖，故得 (6)。这里在整个圆盘上先固定算子，只在估计边界各点时分别换坐标。

对两枚波使用 $|\langle \xi,A\eta\rangle|^2\le\langle\xi,|A|\xi\rangle\langle\eta,|A|\eta\rangle$，即得 (1)，并在两枚磁点各自的上述复邻域内也成立。此处尚不能把 (3) 用给 $|A|$，因为取绝对值丢失中心化。

## 共同平移再插值

在空间二维中可取单位向量 $n$ 使 $n\cdot\mathbf y_1,n\cdot\mathbf y_2\ge0$，相反时取垂直方向。令
$$
 F(u)=\langle V_{h_1}(\mathbf y_1+un), A V_{h_2}(\mathbf y_2+un)\rangle.
$$
实 $u$ 时按此式，复延拓在第一槽用 $\bar u$，故由 (6) 对每个固定整数 $N$ 有
$$
                      |F^{(N)}(u)|\le C_N K(h) h^{-N}\|A\Omega\|
                                    \qquad (u\in\mathbb R).
$$
取 $l=h(r/h)^\lambda$，$0<\lambda<1$。对 $j=1,\ldots,N$，当 $r/h$ 足够小时，$N l<h$ 且 $l\gg r$。此时 $u=j l$ 的两枚磁波都在边距 $l/2$ 的右侧。对原本的中心化偶 $A$ 用 (4) 和 (3)，得
$$
 |F(jl)|\le C K(l)(r/l)^p\|A\Omega\|
     \le C K(h)(r/h)^{p-\lambda(p+2\beta)}\|A\Omega\| ,
$$
其中 $\beta<3/4$ 为磁滑动上幂。以 $N$ 个值插值到零点，导数余项再付 $C_N K(h)(l/h)^N\|A\Omega\|$。先选 $\lambda$ 小使 $p-\lambda(p+2\beta)>q$，再取 $N\lambda>q$ 即得 (2)。剩余有限倍径区间可直接用 (1)。

## 不能省去的前提

本页不证明 $M^{-2}\Theta$ 是逐菱形局域的真空向量，其中 $M$ 为质量算子、$\Theta$ 为应力迹。若只有逐楔的标准实空间归属，(3) 还缺局域真空向量的[远平面输入][screen]。此外，对不同的楔未必可用同一个局域算子取绝对值。特别地，不能把[半空间逆质量稿](../../20261211-ising-c4-07-radial-comparison/metric/halfspace.md)的逐平面上盖直接代入 (6)。

[field]: ../../20261211-ising-kac-fold/modular/energy.md
[wedge]: ../../20261211-ising-kac-fold/modular/wedge.md
[screen]: ../../20261211-ising-c4-08-even-spectrum/screen.md
