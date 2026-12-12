# 真面法向读数与迹的二次水平展开

**ising-06，Lacia，版本 1，2026-12-12 UTC。** 采用[三个动量 (1)–(2)](phase.md)、[双远端 (1)–(2)](far.md)、[投影 (1)–(8)](projection.md)、[真面能量域 (1)–(3)](domain.md)、05 端[镜奇消去 (1)][cancel]、[应力迹 (2)–(6)][trace]、[标架 (1)–(4)][frame]及其候选输入。在任一枚实际切线 $X$ 上，$U_{t,k}$ 为高度 $t$ 的迹点预测在动量 $k$ 的像，$N_X$ 为能量域稿的真面法向读数。记 $r=|k|$，$X_t$ 为以 $t$ 作长度单位的切线。

## 结论

以 $F$ 表 $(0,1)$ 的迹点壳代表，$Q_X(x,y)=Q_F(x,y)$ 是[双远端稿](far.md)的密度。若有必要，可在单位高度保持固定余量后对壳选择水平正交平均，密度在同时正交变换下不变。写 $b=\mathfrak a_X(1)$ 为真面能量域稿所用包络，$\chi_s$ 为 $|d|$ 上光滑径向二幂分割，和为一。设
$$
    J_X=\sum_s\iint |d|^2\chi_s(d)\,|x|^2 Q_X(x,x+d)\,d^2x\,d^2d,
     \qquad
    L_X=-\tfrac12\int_0^\infty m e^{-m}d\rho_{0,X}(m)-\tfrac14 J_X .
                                                                    \tag{1}
$$
$J_X$ 的每一档绝对可积，作完积分后是与分割无关的绝对级数。$|J_X|+|L_X|\le C b$。存在固定 $\epsilon>0$，使
$$
   \boxed{\qquad
      (N_X(k),U_{t,k})_k
         = \frac{r^2}{t} L_{X_t}+
               O\!\left(\frac{r^2}{t}(rt)^\epsilon\mathfrak a_X(t)\right),
                              \qquad 0<rt\le1 .
         \qquad}                                                     \tag{2}
$$
特别是每个固定的 $k\ne0$，在 $t=0$ 端只剩一次逆高度的上盖。这里未把 $t=0$ 时的应力迹用作二次空间向量。(1) 用的是**带标记位置的二次矩**，与[三个动量稿 (4)](phase.md)中的相对位移四次矩不同。

## 从真面梯度读出两项

先取 $t=1$。以 $Y(k)=J_k\Lambda_k^{1/2}U_{1,k}$，这里带下标 $k$ 的 $J_k$ 是梯度嵌入，与标量 $J_X$ 不同。由[投影稿](projection.md)和[能量域稿](domain.md)，$N_X(k)=2\Lambda_k^{1/2}J_k^*D(k)$，故
$$
 \boxed{\quad
     (N_X(k),U_{1,k})_k
          = \int_0^\infty m^2e^{-\sqrt{m^2+r^2}} d\rho_{0,X}(m)
                   +\iint |d|^2 e^{ik\cdot x}Q_X(x,x+d)\,d^2x\,d^2d .
       \quad}                                                       \tag{3}
$$
确实第一项是 $2\lim_{h\downarrow0}(T(k,h),Y(k))$，由[标架 (1)][frame]的迹质量槽给出。第二项中的负号来自 $D(k)$ 里还要减 $Q(h)=v_0(|z|^2/2,h)$。配对用[应力迹稿 (2)–(5)][trace]对两点权
$$
                         e^{ik\cdot x}|y-x|^2/2.
$$
该处零高度极限为 $-\int e^{ik\cdot x}|y-x|^2 Q_X(x,y)d^2x\,d^2y/2$。可以在标记端 $x$ 乘相位，因为近对角估计以 $x$ 端绝对值作积分，远端用同稿的二次增长证明，也可直接用[单点能量转移 (1)–(4)](gradient.md)对正高度测试的配对。由平移 $x\mapsto -x$ 得第一槽为 $Q(h)$，第二槽为 $Y(k)$ 的 Fourier 约定。积分按[镜奇稿 (1)][cancel]绝对收敛。$k=0$ 时 (3) 右边两项之和为零，直接用 $T(0,h)=Q(h)$。

第一项按 $r\downarrow0$ 的展开为
$$
  \int m^2 e^{-m}d\rho_0(m)
                -\frac{r^2}2 \int m e^{-m}d\rho_0(m)
                     +O(b^2r^{2+\epsilon}) .
                                                                    \tag{4}
$$
以 $\rho_0([0,M])\le C b^2 M\max(M^{2\delta},M^{-2\delta})$，$\delta>0$ 充分小，见[投影稿 (7) 前](projection.md)。在 $m\le r$ 上误差至多 $Cr^3$ 乘相应质量。$m>r$ 时用 $0\le m+r^2/(2m)-\sqrt{m^2+r^2}\le C r^4/m^3$ 及指数的一阶余项，乘 $m^2$ 后由 $Cr^4 e^{-m}(1+1/m)$ 上盖。两段均足够，且二次项系数至多 $C b^2$。

## 相位估计的平移动量版本

置
$$
        I_s(k)=\iint e^{ik\cdot x}|d|^2\chi_s(d)
                                      Q_X(x,x+d)\,d^2x\,d^2d .
$$
当 $s\ge1$，$r\le1$，
$$
           |I_s(k)|\le C b\,s^{-2-\eta}(1+s r)^{1/2}.              \tag{5}
$$
本页 $\eta>0$ 可多次缩小，同时适用[双远端稿](far.md)。证明时把[三个动量稿 (2)](phase.md)中的 $Y(p)$ 换为 $Y(k+p)$。该稿用过的单层估计只取权的绝对值，故一阶 Taylor 余项在有附加相位 $e^{-ik\cdot x}$ 时仍受 $C b |p|^{3/2+\eta}$ 控制。原式中的 $S_0$ 换成 $S_k$，仍有 $S_{k+p}a=S_k(e^{ip\cdot x}a)$。在三个参数 $0,h,-h$ 的消项全同，只在取余项上盖时有
$$
                   \|L S_k a\|\le C(1+s r)^{1/2}\|L a\|
$$
代替原先的固定常数。这里 $L a$ 是[反对称稿 (1)](cycle.md)的标记压力向量。此不等式在单环上由 $\dot H^{1/2}$ 范数的相位平移和 $s^{-1/2}\|a\|_2\lesssim\|a\|_{\dot H^{1/2}}$ 得到。取 $a=|d|^2\chi_s(d)$，其 $\|L a\|\le C s^{-1/2}$，而 $(L a,Y(k))=-I_s(k)$，由[梯形公式 (5)](trapezoid.md)或 (3) 的单环证明。得到 (5)。

## 对中央部分插值

取[双远端稿](far.md)的 $u=1+\min(|x|,|x+d|)$。将 $I_s$ 分成 $u\ge K|d|$ 的 $I_s^{\rm far}$ 及余下的 $I_s^{\rm mid}$。对小于充分小常数的 $s$，只有第一项。由[双远端 (1)–(2)](far.md)，取 $0<\sigma<\eta$，在大档 $s\ge1$ 有
$$
  |I_s^{\rm far}(k)|\le C b s^{-2-\eta},\qquad
  \iint_{\rm far}|d|^2|\chi_s(d)|\,|x|^{2+\sigma}
                  |Q_X(x,x+d)|\,d^2x\,d^2d\le C b s^{-\eta+\sigma}.
                                                                    \tag{6}
$$
在 $s\le1$，两项都以上盖 $C b s^\eta$ 代替，允许调大常数。对中央部分，$s\ge1$ 时支撑在 $|x|\le C s$。对该部分暂时只有
$$
       \iint_{\rm mid}|d|^2|\chi_s(d)|\,|Q_X(x,x+d)|\,d^2x\,d^2d
                                                 \le C b s^{-1/2}.
$$
这是[镜奇稿 (1)][cancel]第二行的 $s^{-9/2}u^{-3/2-p}$，乘 $|d|^2$，按 $d$ 的面积另付 $Cs^2$，$u$ 在二维的积分有界。这样的绝对上盖单独还不能取二次导数求和。

固定一枚单位向量 $n$，令 $G_s(v)=I_s^{\rm mid}(v n/s)$，$v$ 实。由上面的支撑和 (5)–(6)，
$$
       \|\partial_v^m G_s\|_\infty\le C_m b s^{-1/2},
 \qquad \sup_{|v|\le1}|G_s(v)|\le C b s^{-2-\eta}.
$$
在 $|v|\le1/2$ 上遂有
$$
                 |G_s^{(j)}(v)|\le C b s^{-2-\eta/2},
                              \qquad j=0,1,2,3 .                    \tag{7}
$$
确实取整数 $m>3$ 充分大，步长 $a=c_m s^{-\eta/6}$，在 $v,v+a,\ldots,v+(m-1)a$ 上插值。$j$ 次导数的费用是 $C_m a^{-j}$ 乘小区间上确界及 $C_m a^{m-j}$ 乘 $m$ 次导数上盖之和。第一项符合 (7)，第二项取 $(m-3)\eta/6\ge3/2+\eta/2$ 即可。这里不对频率作复延拓。

## 二阶展开和求和

$G_s$ 是实偶函数。以 $J_{X,s}^{\rm mid}$ 表 (1) 的相应中央档积分，由平面正交对称，
$$
        G_s''(0)=-J_{X,s}^{\rm mid}/(2s^2),
        \qquad |J_{X,s}^{\rm mid}|\le C b s^{-\eta/2}
                                                        \quad(s\ge1).
$$
在其余固定正紧段按绝对二次矩计算。对于远端用 (6)，其二次矩有可和上盖。故 $J_X$ 存在。若改用另一光滑二幂分割，按两份分割的重叠小环重新套用上面证明，各个估计仍有共同常数，绝对级数给相同的和。

当 $sr\le1/2$ 且 $s\ge1$，(7) 给
$$
      |I_s^{\rm mid}(k)-I_s^{\rm mid}(0)+r^2 J_{X,s}^{\rm mid}/4|
                    \le C b s^{-2-\eta/2}(sr)^3 .
$$
求和至多 $C b r^{2+\eta/2}$。$sr>1/2$ 时用 (5)–(6) 求每份原值及零频值，再用上述二次矩的尾部，合计也至多 $C b r^{2+\eta/2}$。远端在全部尺度直接以 $\big|\cos u-1+u^2/2\big|\le C |u|^{2+\sigma}$ 及 (6) 处理。因此有
$$
             \sum_s (I_s(k)-I_s(0))
                      =-r^2 J_X/4+O(b r^{2+\epsilon}),
               \qquad 0<\epsilon\le\min(\sigma,\eta/2).
$$
代回 (3)–(4)，用 $b$ 有共同上盖得 (1)–(2) 在单位高度的结论。$N$ 作为真面读数的纤维量纲为一次逆长度，$U_{t,k}$ 为二次，故
$$
      (N_X(k),U_{t,k})_k=t^{-3}
                  (N_{X_t}(tk),U^{X_t}_{1,tk})_{tk}.
$$
这给任意 $t$ 的 (2)。

**范围与版本**　这里的 $L_X$ 是有号量，尚未给出方向。若切线已有尺度律，则 $L_X=0$。本页既未使用也未证明 $N_X(k)$ 在时间生成元的一阶域中。所用双远端稿 2b8150d85460、分相位稿 f5091c82f6b5、投影稿 3890173803ff、真面能量域 f35ff6e4ed39、05 标架 6751e1b2a50f、镜奇 a6b728caae47、应力迹 dc3a89fab85f。

[cancel]: ../../20261211-ising-c4-05/energy/cancellation.md
[trace]: ../../20261211-ising-c4-05/energy/trace.md
[frame]: ../../20261211-ising-c4-05/evolution/frame.md
