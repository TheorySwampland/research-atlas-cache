# 用沿环滚动的圆盘夹住帽内角的总读数

本页给[单环 (94) 和 (97)](disk.md)中 $P_N(\beta)$ 的另一条识别路线。取零直长。沿用[移动角表 (4) 和末节](lift.md)给出的完整有限臂传递、[带曲率切口的恢复][restore]、[固定场的空间保角搬运][inv]、[薄环远部 (8)](interior.md)和[整段上盖 (7)](collar.md)及各自前件。这里不使用[固定内角 (1)](interior.md)给出的压力公式，也不要求[圆边上导数 (3)–(5)](normal.md)。也可用[角壳上盖 (82)](disk.md)的较强版本，后者另用[短臂](shortarm.md)中的零方向比较。

用 $D$ 记以零为心、半径 $r$ 的活动盘，$d=R+r$。记 $\Omega_\psi$ 为[零直长环段](loop.md)平移到活动盘居中的位置，$P_\psi=\Omega_\psi\setminus\bar D$ 取内部。它等于半径 $r$ 的盘沿以 $(0,d)$ 为心的圆弧，从后端走到零的并扣去末盘。前进方向是 $e=(1,0)$。取 $R,r$ 在正紧段、$1/2<R/r<2$，$\psi\in[3\pi/8,\pi/2]$，两端允许稍作放宽。记 $n=(\sin\phi,\cos\phi)$，$u=n\cdot e$，并写
$$
 \begin{split}
   d\mu_N&=N^2r[\,h(Nr)-H_{\Omega_\psi}(rn)\,]\,d\phi\,dR\,dr\,d\psi
                                  \qquad(u>0),\\
   T_N(\delta;w)&=\int_{u\ge\delta} w(R,r,\psi)\,u\,d\mu_N .
 \end{split}
$$
$H$ 一律在放大 $N$ 的图上取有根平均。测试 $w$ 非负光滑，支在上述开域内。由包含，$\mu_N$ 非负。

**命题。** 若两列都有以上输入且固定场同为 $Q$，则
$$
 \boxed{\qquad
      \lim_{\delta\downarrow0}\limsup_{N\ {\rm 在第一列}}
                        T_N(\delta;w)
      \ \le\
      \lim_{\delta\downarrow0}\liminf_{N\ {\rm 在第二列}}
                        T_N(\delta;w)<\infty .
       \qquad}                                                       \tag{1}
$$
两列可取相同。交换两列可见，上述两重极限给出的数只由 $Q$ 和测试决定。所用的先后次序允许每个固定小角的极限仅以极限上、下界出现。物理半径和时间的固定光滑平均可一并吸收到 $w$ 中。

## 正距量和两处余量

统一记 $d_N(A:P\mid D)$ 为格胞平移、转角平均后的完整条件互信息，$d_Q$ 为同一平面上的固定场量。下面只用闭包有正距的两翼。它们可以各自贴到 $D$，但在两翼间有两段共同的自由真圆弧，可以横切。合上 $D$ 后的边界为分段光滑的图。因而使用[整份恢复 (7)][restore]和[选取辅助半径][reverse]。在固定正余量的参数紧段，终端小盘在允许半径窗内平均后由有限直臂给共同上盖，见[移动角表末节](lift.md)。没有使用微观斜率的极限。

只为限制一个小增量，再记录两件事。

* 设 $A_m$ 为向外增添的扫片，随 $m\downarrow0$ 递减，$D A_m\subset D_{r+C m}$，$A_m\subset A_h$ 对 $m<h$ 成立。若 $d_Q(A_h:P\mid D)<\infty$，则
$$
                     d_Q(A_m:P\mid D)\ \longrightarrow 0 .          \tag{2}
$$
确实把 $A_m$ 先读，剩余项为 $d_Q(A_h\setminus A_m:P\mid D A_m)$。对 $P$ 中任一内紧矩阵试验，该项就是以 $D A_h$ 和 $D A_m$ 作另一侧的两份互信息之差。后一份夹在 $D$ 和 $D_{r+C m}$ 之间，由盘的外正则及正距传递趋于 $D$ 上的值，见[整臂第 1 节][saturate]。先取下极限再穷尽这些试验，已恢复整份，故得 (2)。有固定 $h$ 的可积上盖时也允许参数平均。
* 在每列，各固定 $\delta>0$ 有 $\limsup_N T_N(\delta;w)<\infty$。而且
$$
  \limsup_N [T_N(b;w)-T_N(\delta;w)]\le C_w\omega(C\delta),
                              \qquad 0<b<\delta<1/4 .              \tag{3}
$$
第一项用[固定内段的原格上盖 (100) 后](disk.md)及[移动角表 (4)](lift.md)。只需固定有限个内段。第二项在上、下端各用一次[整段上盖 (7)](collar.md)，这里 $\omega(s)=i_Q(2)-F'_{Q,+}(s)\to0$。两者也可对整个稍宽的参数窗取固定平台。这保证所有下文的 $w$ 一致范数误差能在固定紧段上扣掉。此处及 (1) 的书写中，$N$ 总是取到相应列上。

## 两份盘外区域

用盘坐标 $z=(x+iy)/r$，记
$$
                   g_\xi(z)=\frac{z+\tanh\xi}{1+z\tanh\xi}.
$$
取固定充分大的 $C$，对固定小 $\xi>0$ 用
$$
       P^+=g_\xi P_{\psi+C\xi},\qquad
       P^-=g_{-\xi} P_{\psi+C\xi}.
$$
在这些式子中先换到盘坐标，随后换回。$P^+$ 覆盖 $P_\psi$ 闭包在盘外的相对邻域，$P^-$ 的闭包在 $\Omega_{\psi+2C\xi}$ 内，离该环段的边界有正余量。这里第二处包括 $P^-$ 在盘周的接触集。用[两条环边的外扩](normal.md#两类测试端的外扩条件)中的几何计算即可。具体地，$g_\xi$ 的速度是 $1-z^2$。在以 $id/r$ 为圆心的内、外圆上，到接点角距为 $\theta$ 时外法速均为 $2(d/r)\sin\theta$。两个接点沿活动盘周向前，后帽靠增大 $\psi$ 的运动留出余量。对从 $\psi+C\xi$ 再到 $\psi+2C\xi$ 的包含施 $g_{-\xi}$ 即得第二处。$P_\psi$ 的接触集是闭后半圆，故 $P^-$ 的接触集严格落在 $u<-c\xi$ 内。所有变换在所需有界图上无极点。

## 向内缩半径给出上盖

固定 $0<\kappa<\delta/2$，再取 $0<\xi\ll\kappa$。由 $D$ 沿 $e$ 直走，中心为 $se$、半径为 $r-\kappa s$，到 $s=h$ 为止，记扫入盘外的部分为 $A_h^{\rm lin}$。这里 $h>0$ 固定得足够小，可依赖 $\xi$。新翼与 $P^+$ 有正距。把
$$
                B(h)=\int w\,d_Q(A_h^{\rm lin}:P^+\mid D)
                                     \,dR\,dr\,d\psi
$$
写在 $Q$ 中。则第一列有
$$
     (1-\kappa/\delta)\limsup_N T_N(\delta;w)
                               \ \le\ \liminf_{h\downarrow0} B(h)/h .
                                                                    \tag{4}
$$
确实用[向外扫 (2)](interior.md)，仅留 $u\ge\delta$ 的根。历史包括当前盘，添 $P^+$ 后包括摆正的真实环段。实际环段外片的移动量为 $O(h)$，相对邻域已在 $P^+$ 内。根速 $u-\kappa\ge(1-\kappa/\delta)u$。历史自身在这些根处的额外条件只在薄环远部，用该稿 (8) 及随后的截角论证，其费用先送 $N$ 后除 $h$ 送零。换 $r-\kappa s$ 为积分变量，测试误差按固定内段上盖消去。最后整翼按固定 $h$ 传递，给 (4)。这一步未把 $B(h)/h$ 换成单侧压力。

## 真实环上的一段滚动

置
$$
  c(s)=\big(d\sin(s/d),d(1-\cos(s/d))\big),\qquad
  r_s=r+ks,\quad R_s=R-ks,\qquad 0\le k\le k_1 .
$$
取 $0<k_1\ll\xi$。令 $D_s(k)$ 为以 $c(s)$ 为心、半径 $r_s$ 的盘，
$$
    U_s(k)=\bigcup_{0\le t\le s} D_t(k),\qquad
    A_s(k)=U_s(k)\setminus\bar D .
$$
允许 $k=0$，此时即为普通定半径滚动。在 $c(s)$ 处以前进切向为新横轴，取环角 $\psi+2C\xi$、半径对 $(R_s,r_s)$ 的真实环段 $\Omega_s$。只要 $h$ 充分小，$0\le s\le h$ 时有
$$
          D_s(k)\subset U_s(k)\subset U_s(k)\cup P^-
                                      \subset\Omega_s .           \tag{5}
$$
前面走过的每个圆心仍在同一根中心弧上，且当时半径不超过 $r_s$。$P^-$ 用上一节所留余量。$P^-$ 和 $A_h(k_1)$ 有共同正距，因为在接触集附近，增长率 $k$ 小于后退的法速。固定这些参数后，扫片、盘和测试端均有前述切口。补记扫片的规则性。在可能碰到扫过边界的有界薄环内，
$$
      t\longmapsto |z-c(t)|^2-(r+kt)^2
$$
的二阶导数是 $2(1-k^2)-2(z-c(t))\cdot c''(t)>c_0>0$，由 $r/d<1$ 且 $h,k_1$ 足够小。此处 $z$ 用实际平面长度。极小点在端点或区间内部，分别给圆弧和与之相切的光滑包络。新增站恰由末盘的 $u+k>0$ 部分扫入，$u$ 取当前标架下法向的前向分量。

## 以扩径速度的导数计费

仍在原格上，记
$$
        C_N(s,k)=d_N(A_s(k):P^-\mid D),\qquad
        \overline C_N(s,k)=\int w C_N(s,k)\,dR\,dr\,d\psi .
$$
$\overline C_Q$ 表用 $d_Q$ 计算的同一个量。记 $q_N(s,k;n)$ 为末盘弧上的一枚根与 $P^-$ 在给定当前 $U_s(k)$ 其余站后的条件互信息，取有根转角平均。则
$$
 \begin{aligned}
     \partial_s C_N(s,k)&=N^2 r_s\int_{u>-k}(u+k)q_N\,d\phi ,\\
     \partial_k C_N(s,k)&\ge N^2 r_s\int_{u>-k}s\,q_N\,d\phi .
 \end{aligned}                                                       \tag{6}
$$
两式只用首次进入的面积换元。第二式在 $s$ 固定时增加 $k$，整份 $U_s(k)$ 非降，末盘的活动弧正好以法速 $s$ 进入，另有包络部分的非负费用。$P^-$ 和 $D$ 均不随 $s,k$ 变化。固定格距上可直接按两个参数的单变量绝对连续版本使用。

对 $u>0$，由 (5) 及根熵增的单调性，
$$
       0\le q_N(s,k;n)\le h(Nr_s)-H_{\Omega_s}(c(s)+r_s n) ,        \tag{7}
$$
其中 $n$ 已随当前标架转动。在 $-k<u\le0$ 处不作这个比较。以下以 $0<k_0<k_1$，$L=\log(k_1/k_0)$ 及 $dk/(L k)$ 为概率密度。另取 $0<m<h$。取 $0<\lambda<1$。将 (6) 第一式在 $m\le s\le h$、$u<k/\lambda$ 上的部分取平均，所得量至多
$$
 \begin{split}
       \frac{1+1/\lambda}L\int_m^h
           [\,\overline C_N(s,k_1)-\overline C_N(s,k_0)\,]\frac{ds}{s}
              \le \frac{(1+1/\lambda)\log(h/m)}L \overline C_N(h,k_1).
 \end{split}                                                         \tag{8}
$$
确实这段 $0<u+k\le(1+1/\lambda)k$，直接用 (6) 的第二式即可。$s<m$ 的全部费用至多 $\overline C_N(m,k_1)$。先固定扫长，随后可以令 $L$ 任意大。

余下 $u\ge k/\lambda$ 的部分有 $u+k\le(1+\lambda)u$，且 $u\ge k_0$。用 (7)，在每份 $s,k$ 上换变量 $(R,r,\psi)\mapsto (R-ks,r+ks,\psi+2C\xi)$，Jacobian 为一。相应权与
$$
                    w_\xi(R,r,\psi)=w(R,r,\psi-2C\xi)
$$
之差至多 $C_w h$ 乘一份固定非负光滑平台 $w_0$。由 $\overline C_N(h,0)\le\overline C_N(h,k)$，得到
$$
 \boxed{\begin{split}
 \overline C_N(h,0)\le{}&
       \overline C_N(m,k_1)
        +\frac{(1+1/\lambda)\log(h/m)}L\overline C_N(h,k_1)\\
   &+ h(1+\lambda)
                [\,T_N(k_0;w_\xi)+C_w h T_N(k_0;w_0)\,].
 \end{split}}                                                       \tag{9}
$$
若 $k/\lambda>1$，当次活动弧可全部由 (8) 支付。这样在 (9) 中不需要无权积分或 $k_1/\eta$ 的上盖。

沿第二列取下极限，三份整翼量均在固定参数上传给 $Q$。记
$$
                T_-(w)=\lim_{\delta\downarrow0}
                              \liminf_{N\ {\rm 在第二列}}T_N(\delta;w).
$$
它有限，由 (3) 及固定内段上盖。先令 $k_0\downarrow0$，再由 (2) 令 $m\downarrow0$，最后令 $\lambda\downarrow0$，得到
$$
               \overline C_Q(h,0)/h\ \le\ T_-(w_\xi)+C'_w h .      \tag{10}
$$
三次极限时 $h,k_1,\xi$ 始终固定。$w_0$ 一项直接用 (3) 对同一固定平台得到的共同上界。这里也可先选达到 $T_N(k_0;w_\xi)$ 下极限的子列。对 $\psi$ 的平移只改变测试，故 $T_-(w_\xi)\le T_-(w)+C''_w\xi$。

## 保圆变换把上盖放进下盖

变换 $g_{-2\xi}$ 把 $P^+$ 精确送到 $P^-$，保持 $D$。当 $\xi$ 相对 $\kappa$ 足够小、随后 $h$ 充分小时，
$$
                   g_{-2\xi} A_h^{\rm lin}\subset A_h(0).           \tag{11}
$$
这里直接在盘坐标计算。沿初盘的法向 $n$，直走新翼只有在 $u>\kappa$ 时才非空，其径厚至多 $h(u-\kappa)$。这是因为半径 $r-\kappa s$ 的根式部分不超过 $r-\kappa s$。在所用有界片上 $g_{-2\xi}$ 和恒等映射的 $C^1$ 差为 $O(\xi)$，故新点的法向投影 $n'$ 有 $u'=n'\cdot e\ge\kappa-C\xi$，径厚至多 $h(u'-\kappa+C'\xi)$。另一方面末端定半径滚动盘的圆心是 $he+O(h^2)$，它与初盘在 $n'$ 上共同盖到距盘边 $hu'-C''h^2$。选 $C'\xi+C''h<\kappa$ 即得 (11)。以保角搬运和两翼包含，
$$
                         B(h)\le\overline C_Q(h,0).
$$
合并 (4)、(10)，先送 $h\downarrow0$、$\xi\downarrow0$，再送 $\kappa\downarrow0$，给
$$
           \limsup_{N\ {\rm 在第一列}}T_N(\delta;w)\le T_-(w).
$$
最后缩小 $\delta$ 即得 (1)。

取 $w$ 含[单环 (94)](disk.md)的 $16(R+r)$ 和指定半径权。环角区间的示性函数可用略大、略小的光滑测试夹住。固定内段的一致上盖适用于每个环角，因 (100) 的比较只需离开其余边界的共同余量。两端的尾部先用 (3) 在整个放宽区间上消掉。因此也可取原环角区间。令 $\delta=\sin(\beta/2)$，在任何固定倍率角窗上平均，按非负性夹到两端值。于是 (1) 恰给 (97) 右边所需的 $P_N(\beta)$ 的两重极限识别。

[restore]: ../../20261214-fixed-point-subtraction/work/restore.md
[reverse]: ../../20261214-fixed-point-subtraction/work/reverse.md
[inv]: ../../20261214-fixed-point-subtraction/work/inversion.md
[saturate]: ../../20261214-fixed-point-subtraction/work/saturate.md
