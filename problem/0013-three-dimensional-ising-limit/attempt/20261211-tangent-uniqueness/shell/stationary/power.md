# 首态平移平均的一致高矩

采用[平方重权 (1)、(4)、(9)](square.md)、[平面预测 (4)][count]、[尺度换元 (5)][transport]、[单磁窗 (1)](probe.md)、[标记传递 (1)][domain]、[标记传播 (1)][propagation]、[两端跳率 (2)][rate]、[乘法 (3)][axis]及各项候选输入。保留[短时磁模](loss.md)里的归一，$U=Z_r(f)$，$0<r\le1$，$|f|\le1$，支撑在固定紧集。令 $\pi$ 为真面律，$D$ 为真面梯度，$P_t=e^{-tA}$ 为物理半群，$S_t=e^{-tK}$ 为标记半群。$K$ 非负自伴，$\mathscr H=L^2(\mu)$，$\mathscr V=\operatorname{Dom}\sqrt K$ 用非齐次型范数。写 $\mathscr V^*$ 为以 $\mathscr H$ 作枢轴的对偶。以下结论对实际切线一致。

## 结论

存在 $\delta>0$ 和常数 $C$ 使
$$
                      \boxed{\qquad \|U\|_{2+\delta}\le C .\qquad}    \tag{1}
$$
特别对任意 $q>0$ 和固定紧片 $Y$，有 $E U^2 M(Y)^q\le C_{q,Y}$，由[质量矩 (2)][density]。不再要求两片分离。证明在切成小块后使用截尾的保序法向梯度，不需要 $U$ 本身有一致能量，也不预设 $U$ 会收敛到哪一类场。

## 两个分离片上的物理增量

取有正距离的两枚紧片 $S_1,S_2$。令 $\chi_i$ 为光滑紧支的位置截断，在 $S_i$ 的固定邻域为一，两支撑仍有正距。任取 $0<\nu<p-1$，$p$ 为严格壁臂幂，则
$$
              \|\chi_1 S_s\chi_2\|_{\mathscr V^*\to\mathscr V}
                              \le C s^{-1+\nu}\qquad(0<s\le1).     \tag{2}
$$
为证，令 $\chi$ 为其中一个截断，$B$ 为离其支撑有正距的任意位置集。由[标记传播 (1)][propagation]在尺度 $s$ 的网格求行列和，
$$
      \|\chi S_s\mathbf1_B\|_{\mathscr H\to\mathscr H}
                    \le C s^{2p-2}.
$$
确实只须在 $\mathbb Z^2$ 上对距离至少 $c/s$ 的位置求 $(1+|i-j|)^{-2p}$ 的尾，较大的 $s$ 直接用无权界。取 $\|b\|_{\mathscr H}\le1$、$v=S_s\mathbf1_B b$。有 $\|Kv\|\le C/s$，$\mathfrak h(v)=\|\sqrt K v\|^2\le C/s$。按[乘法 (3)][axis]证明里的乘积式和[两端跳率 (2)][rate]取 $\eta=2\nu$，
$$
 \begin{aligned}
       \mathfrak h(\chi v)
          &=\Re\langle\chi^2 v,Kv\rangle
               +E\iint k(y,z)(\chi(y)-\chi(z))^2
                                \Re(\bar v_y v_z)M_y M_z\\
          &\le C\big(s^{-1+2p-2}+s^{-1+2\nu}\big).
 \end{aligned}
$$
因此 $\|\chi S_s\mathbf1_B\|_{\mathscr H\to\mathscr V}\le C s^{-1/2+\nu}$。不要求正距时，同一范数由乘法和谱定理至多 $C s^{-1/2}$。在 $S_{s/2}S_{s/2}$ 的中间把位置一分为二，每块离两端之一有正距，每项一边用正距估计，一边用普通估计，取对偶得到 (2)。

若 $w_i$ 属于物理型域，记 $e_i=\|(1-\chi_i)D w_i\|_{\mathscr H}$，则
$$
 \begin{split}
    |\langle w_1,(1-P_t)w_2\rangle|
       \le C t^\nu\|w_1\|_2\|w_2\|_2+
         C\sqrt t(e_1\|w_2\|_2+e_2\|w_1\|_2)+C t e_1 e_2 ,
                         \qquad 0<t\le1 .                            \tag{3}
 \end{split}
$$
由[联合闭型 (2)][form]，$\|D^*v\|_2\le\|v\|_{\mathscr V}$，故 $\|D w_i\|_{\mathscr V^*}\le\|w_i\|_2$。左边的配对等于 $\int_0^t\langle Dw_1,S_s D w_2\rangle\,ds$。两边同时留截断时用 (2)，其余项用 $\|S_s D w_i\|_{\mathscr H}=\|D P_s w_i\|_{\mathscr H}\le C s^{-1/2}\|w_i\|_2$ 和余部的二次范数。即得 (3)。此估计允许 $w_i$ 依赖整张面，只有梯度的标记位置须近似局限在给定片内。

## 分离截尾配对

设 $U_i=Z_r(f_i)$，$0\le f_i\le1$，支于 $S_i$。取 $w_i=(U_i-L)_+$ 或 $w_i=(-U_i-L)_+$，$L\ge1$。由[平方重权 (4)](square.md)所用互测及链式法则，$e_i\le C\sqrt r$。对任意 $\varepsilon>0$ 有
$$
     E w_1 w_2\le \varepsilon(\|w_1\|_2^2+\|w_2\|_2^2)
                                + C_\varepsilon(L^{-\gamma}+r)      \tag{4}
$$
其中 $\gamma>0$。先以 (3) 取充分小的固定 $t$ 并用 Young，故只须处理 $\langle w_1,P_t w_2\rangle$。

取一张离两片都有正距的固定远表 $\mathcal O_R$，记 $G=E[U_1^2\mid\mathcal O_R]$、$Y$ 为高度 $t$ 的整张平面记录、$m=E[w_1\mid Y,\mathcal O_R]$。在 $G\le L^{1/2}$ 上由[平面预测 (4)][count]证明中的条件密度上盖和 $w_1\le U_1^2/L$ 得
$$
                             m\le C_{R,t} L^{-1/2}.
$$
在余事件上由条件 Jensen 及[平方重权 (1)](square.md)，
$$
       E m^2\mathbf1_{\{G>L^{1/2}\}}
          \le E U_1^2\mathbf1_{\{G>L^{1/2}\}}
                 \le C L^{-\theta/2}+C r .
$$
这里 $E G$ 有一致上盖。故 $\|m\|_2^2\le C_{R,t}(L^{-\theta/2}+r)$。与顶面 $w_2$ 的配对先换入 $m$，再用 Young 得 (4)。对下面的固定有限个片只需取共同 $\gamma>0$。对所有这些估计，常数依赖两片的最小距离，允许该依赖非常大。

## 缩小片上的截尾递推

由有限分解和平移，只须考虑 $f\ge0$、支在单位方片。记
$$
      F(T)=\sup E (|U|-T)_+^2 ,
$$
上确界遍及实际切线、$0<r\le1$ 和这组 $f$。$F(0)<\infty$ 由[短时间 (7)](short.md)。将方片等分为 $N^2$ 枚边长 $l=N^{-1}$ 的小方片，$f_i$ 为相应限制，界线取任一分法。先设 $r\le l$。由[尺度换元 (5)][transport]，在以小片为单位的实际切线上，
$$
         U_i=l^2 \frac{a_r(l)}{a_r(1)}\, Z_{r/l}^{[l]}(\widetilde f_i),
                   \qquad
        l^2 \frac{a_r(l)}{a_r(1)}\le C_0 l^{2-\beta}=:b_l .
$$
$\widetilde f_i$ 为拉回单位方片的面权，最后用[单磁窗 (1)](probe.md)及磁滑动幂。所以对 $L=T/N^2$，
$$
                    E (|U_i|-L)_+^2\le b_l^2 F(L/b_l).
$$
由 $(|U|-T)_+\le\sum_i (|U_i|-L)_+$ 展开平方。闭包相接或相同的每行至多九项，用二次不等式。其余每对以 (4) 分四项使用。对固定 $N$ 取 $\varepsilon$ 充分小，得到
$$
       E (|U|-T)_+^2\le C_1 N^2 b_l^2 F(T/(N^2 b_l))
                                    + C_N(T^{-\gamma}+r),           \tag{5}
$$
$T\ge N^2$，$C_1$ 不依赖 $N$。因 $2-\beta>1$，可固定 $N$ 使 $C_1N^2 b_l^2<1/2$，同时 $B=N^2 b_l>1$。

最后用[平方重权 (9)](square.md)去掉 $r$。选 $b>0$ 使 $b(2+\eta)\beta<\eta$。当 $T$ 足够大且 $r\le T^{-b}$ 时自动有 $r\le l$，(5) 可用。当 $r>T^{-b}$ 时，直接用 $\|U\|_{2+\eta}\le C r^{-\beta}$，给左边至多 $C T^{-\eta+b(2+\eta)\beta}$。综上对某个 $\gamma'>0$，
$$
               F(T)\le\tfrac12 F(T/B)+C T^{-\gamma'} .
$$
取 $0<\sigma<\gamma'$ 使 $B^\sigma<2$，乘 $T^\sigma$ 迭代得 $F(T)\lesssim T^{-\sigma}$。用 $E U^2\mathbf1_{|U|>2T}\le4 F(T)$，任取 $0<\delta<\sigma$ 便证 (1)。

本页仍无 $D U$ 的一致二次上盖，亦不把 (1) 用于相对梯度和跳核的乘积而不先作分部。

[count]: ../../harnack/rotation/count.md
[transport]: ../../harnack/rotation/transport.md
[domain]: ../../harnack/rotation/domain.md
[propagation]: ../../harnack/rotation/propagation.md
[rate]: ../../harnack/rotation/rate.md
[axis]: ../../harnack/rotation/axis.md
[density]: ../../harnack/rotation/density.md
[form]: ../../../20261211-ising-c4-07-radial-comparison/shell/form.md
