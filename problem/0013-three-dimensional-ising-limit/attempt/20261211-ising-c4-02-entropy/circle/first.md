# 只在联络循环方向后作用一次角能量

Lacia，`ising-02`。采用[角调制稿](modulation.md)的模型及候选上游，仍在伸缩不变概率的增广网上取有限剪切谱，$d\ne0$，仅在 $d$ 的角谱几乎处处恰有两位置的分支。取真长度 $x=\lambda>0$，实 $h\in C_c^\infty(I)$，$I\Subset(0,\pi)$，$a=hd\ne0$。以下不要求精确二位置传播、全局联络图界或 $J(fa)$ 有普通代表。

## 结论

下列条件不能同时成立。

* 对每个整数 $l\ge0$，$T^l a\in\operatorname{Dom} A$。$T$ 以角型作用于前一向量时对整个角型域有该普通代表。存在 $C\ge1$ 使
$$
             \|T^l a\|+\|A T^l a\|\le C^{l+1}\qquad(l\ge0).          \tag{1}
$$
* 某个 $0\le\delta<1/2$ 满足
$$
               \|e^{sT}a\|_{\mathcal V_A}\le C'e^{\delta |s|}
                                            \qquad(s\in\mathbb R).
                                                                    \tag{2}
$$

这里 $\mathcal V_A=\operatorname{Dom}\sqrt{1+A}$，$T=iC$ 的 $C$ 为 08 [径向联络 (1)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md#结论)的角型，与上盖常数分别读取。与前稿相比，不必在 $A T^l a$ 上再作任何角作用。尤其 $A$ 可以将 $T$ 循环空间中的测试送到其正交补带有分量的向量。

证明分为两次使用内向质量波。第一次只用首项，须将角调制一侧的混合二阶项和对应径频项在余波中也配对消去。第二次要保留首阶修正，但只需标量配对，可把受迫项的正弦商移到接收窗，故 $A$ 只在一槽出现。

## 首项与正弦商

令 $\mathcal L=\overline{\operatorname{span}}\{T^l a:l\ge0\}$。由 (1) 与[两列稿的对数凸性](word.md#所生成的角空间)，$T$ 在 $\mathcal L$ 上有有界斜 Hermitian 延拓。下文只在这一空间及其上取值的函数上使用该延拓。由 (1)，$e^{sT}a$ 是在 $A$ 的图中收敛的整级数，任意固定阶导数也如此。其 $T$ 作用与原角型相符。相关测试仅见同一二位置角支撑，因角梯度为零，见[内向波稿 (3)](incoming.md#所需的较弱条件)。写
$$
          H=\mathsf M^2=-D_0^2+U/x^2,\quad
          D_0=\partial_x+T/x,\quad U=A-1/4+T^2
$$
于所用紧带测试。径向光滑乘子及指数中光滑的实参数都可先截断级数使用。质量图记 $\mathcal V=\operatorname{Dom}\mathsf M$。

取实 $g$ 在正长度紧带光滑紧支，$a_0=a$ 或 $Ta$，时间 $0\le s\le s_0<\inf\operatorname{supp}g$，$v_k=e^{ikx}g(x)a_0$，$k\to+\infty$。用[角调制稿 (1)–(3)](modulation.md#在角导数小的区域调制)的 $\Theta,R,M_n$，大盒覆盖整段传播范围。写
$$
 \begin{split}
    &P_\sigma(x,s)=
           e^{\log((x+\sigma s)/x)T}g(x+\sigma s)a_0,\qquad
      W_\sigma=e^{ik(x+\sigma s)}P_\sigma,\qquad \sigma=\pm1,\\
    &W^c=\tfrac12(W_++W_-),\qquad W^s=(W_+-W_-)/(2ik).
 \end{split}
$$
支撑外延为零，无需在非正长度取对数。则 $C_s=\cos(s\mathsf M)$、$S_s=\sin(s\mathsf M)/\mathsf M$ 满足
$$
 \begin{aligned}
   C_s(e^{in\Theta}v_k)&=e^{in\Theta} W^c+r^c_{k,n},&
       \|r^c_{k,n}\|_{\mathcal V}&=O(1),&
       \|r^c_{k,n}\|&=O(k^{-1}),\\
   S_s(e^{in\Theta}v_k)&=e^{in\Theta} W^s+r^s_{k,n},&
       &&\|r^s_{k,n}\|&=O(k^{-2}).
 \end{aligned}                                                       \tag{3}
$$
各界对 $s$ 及全部 $n\ge0$ 一致。

确实 $\sigma\partial_s P_\sigma=D_0 P_\sigma$。由[角调制稿的交换步骤](modulation.md#调制后内向波的余项)，$[H,e^{in\Theta}]$ 在这些二位置质量图向量上为零，故
$$
   (\partial_s^2+H)(e^{in\Theta}W_\sigma)
                   =e^{in\Theta+ik(x+\sigma s)} x^{-2}U P_\sigma .
$$
振幅及其一阶时间导数普通有界，仅用 (1)。在 $W^c$ 的余项中用正弦商作时间卷积，即得质量图上盖。普通空间再对 $e^{ik\sigma s}$ 作一次时间分部，因正弦商的时间导数为余弦，获得 $1/k$。$W^s$ 的受迫项同理，另有 $1/k$ 因子。其初始位移为零，初速度除 $v_k$ 的调制外还多
$$
          (ik)^{-1}e^{in\Theta+ikx}D_0(g a_0) .
$$
对 $z=D_0(g a_0)$ 有 $\|e^{in\Theta+ikx}z\|_{\mathcal V^*}=O(k^{-1})$，用[角调制稿 (5)](modulation.md#调制后内向波的余项)在有限字词上的证明即可。此处 $z$ 为 $T^l a$ 乘紧带光滑函数之和，$[H,x]z=-2 D_0 z$ 有普通代表。正弦商从 $\mathcal V^*$ 到普通空间一致有界，得最后一界。以上不要求 $T$ 能作用于 $U P_\sigma$。

## 在余波中合并混合项

取[角调制稿 (6)–(10)](modulation.md#第一槽的二阶项)所用 $u\in\mathcal E$、实接收窗 $p$、$P_k=e^{ikX}p_0$、$\Phi_k=\int\rho(s)e^{-iks} C_s ds$，其中 $X,p_0$ 在大盒内分别恢复 $x,p(x)$，且 $\|p_0\|_\infty\le C_p$ 与大盒无关。取 $a_0=a,\ v=v_k$，令
$$
  V_k=\int\rho(s)e^{-iks} W^c(s)ds,\qquad
          r_n=\Phi_k e^{in\Theta}v-e^{in\Theta}V_k .
$$
于是 $\|r_n\|_{\mathcal V}=O(1),\ \|r_n\|=O(k^{-1})$。$K=[J,\Theta],\ J=\mathsf M S$，设 $\mathcal B$ 为同稿的转动二重交换子。

给定 $\gamma>0$，用光滑窗 $\xi$，$0\le\xi\le1$，在 $[-1,1]$ 为一，在 $[-2,2]$ 外为零，置
$$
    D=1+\mathcal B(\Theta,X),\qquad
        \tilde u=\xi(D/\gamma)u,\qquad
        u_n=M_n P_k\tilde u,\qquad u_0=P_k\tilde u,\qquad n=k^2 .
$$
$D$ 在所用二位置大盒为零，故在与 $V_k$ 的主项配对时可在 $J$ 或 $K$ 内去掉 $\xi(D/\gamma)$。确实该乘子在完整读数邻域恒一，用 08 [转动局部性 (3)](../../20261211-ising-c4-08-even-spectrum/crest/transfer.md#转动的局部性)。

本步需要的估计是
$$
     \frac{\langle Ju_n,r_n\rangle}{-in}
                +ik\langle u_n,r_n\rangle=O(\gamma)+o(1),\qquad
                      \frac{\langle Ju_0,r_0\rangle}{n}=o(1).        \tag{4}
$$
先固定 $\gamma$ 再送 $k\to\infty$。$O(\gamma)$ 的常数不依赖 $\gamma$。按 07 [乘子链](../../20261211-ising-c4-07-radial-comparison/commutator/power.md)对固定 $\tilde u$ 作展开，逐项说明。

* 零阶及一阶项在除 $n$ 后均为固定 $\mathcal V^*$ 向量乘一枚有界乘子。该乘子及共轭的质量梯度平方至多 $O(k^2)$，由[角调制稿 (2)–(3)](modulation.md#在角导数小的区域调制)。将乘子移到 $r_n$，普通范数趋零，质量图范数至多 $C(\|r_n\|_{\mathcal V}+k\|r_n\|)=O(1)$。故在质量图弱趋零，与固定对偶配对为 $o(1)$。此处若先用对偶算子范数估计乘子，再用 $r_n$ 的整个质量图上盖，就会丢掉所需的小量。
* 二阶项均为普通向量。两次微分都在 $M_n$ 上时，除 $n$ 后模至多 $C n\sqrt R\,\mathbf1_{R\le 2/n}|\tilde u|$，按谱取值。再除 $k$ 一致有界于 $C|\tilde u|$ 且逐点趋零，因为 $R=0$ 时本身为零。故普通范数是 $o(k)$。一次微分落在 $\chi(nR)$、另一次在 $e^{ikX}$ 时，除 $n$ 后也为 $o(k)$，因为 $\chi'(nR)$ 逐点趋零。两次皆在 $P_k$ 及一份在 $p_0$ 的其它项，除 $n$ 后为 $O(1)$。与 $\|r_n\|=O(k^{-1})$ 配对，都得小量。以上亦覆盖 $u_0$ 的全部二阶项。
* 余下的混合项恰为 $nk\,\mathcal B(\Theta,X)u_n$，因为两次相位微分给 $-nk$，链式法则再给负号。因此 (4) 第一式只余 $ik\langle D u_n,r_n\rangle+o(1)$，其模至多 $2\gamma C_p k\|u\|\|r_n\|+o(1)$。

现在[角调制稿 (8)–(9)](modulation.md#第二槽只用图对偶)仍适用。写 $Kv=ikv+Z_k$，其中
$$
                 Z_k=e^{ikx}(g'a+g c/x),\qquad c=h(d+u_\psi).
$$
对
$\langle Ju_n,\Phi_k e^{in\Theta}v\rangle-\langle Ju_0,\Phi_k v\rangle$
先移 $J$ 到第二槽，除以 $-in$，再加 $\langle u_n,\Phi_k e^{in\Theta}Kv\rangle$，结果为 $o(1)$。展开第一槽的两项时，在主波上照前稿 (7)，在余波上用 (4)，得到
$$
   \langle K(P_k u),V_k\rangle+ik\langle P_k u,V_k\rangle
                +\langle u_n,\Phi_k e^{in\Theta}Z_k\rangle
                                    =O(\gamma)+o(1).                \tag{5}
$$
第一项中 $-\mathcal B(\Theta,P_k)=P_k'$ 在二位置上，故微分相位与第二项相消。

## 向量结论

沿用[角调制稿 (11)](modulation.md#长行程恢复第二列)的长行程 $t$ 及窗选取。$g'$ 项的主波在接收窗为零，余波在普通范数为 $O(k^{-1})$。$c$ 项只用 $\|\Phi_k\|\le1$ 及 $\|u_n\|\le C_p\|u\|$。在 (5) 先送 $k\to\infty$，再送 $\gamma\to0$，最后取时间近似单位，得
$$
   \left|\langle Ku,p x^{-T}(x+t)^T a\rangle+
                \langle u,p' x^{-T}(x+t)^T a\rangle\right|
                                  \le C_{p,u}/t .
$$
$\Theta$ 在接收窗的完整读数邻域保持固定，右端常数对大 $t$ 一致。由 (1)、(2) 和[内向波稿的双侧 Laplace 唯一性](incoming.md#双侧-laplace-唯一性)，包括[增长指数的放宽](modulation.md#图增长指数)，得到
$$
                                  c=Ta .                            \tag{6}
$$

## 标量修正只用一次角能量

取 $0<t=y_0-x_0<x_0$，接收窗与发送窗分别支在 $x_0,y_0$ 的充分小邻域，时间 $s$ 在 $t$ 的充分小邻域。这样从两端使用 (3) 都不会到达零长度。对 $u=e^{ikx}p(x)a_1,\ v=e^{iky}g(y)a_2$，其中 $a_1,a_2\in\{a,Ta\}$，记
$$
       X(x)=x^T p(x)a_1,\qquad Y(y)=y^T g(y)a_2 .
$$
以下 $Q(r)$ 只在配对中写，定义为
$$
       \langle X,Q(r)Y\rangle
           =r^{-2}\langle r^{-T}X,U r^{-T}Y\rangle .
$$
右端没有在 $U r^{-T}Y$ 上施加联络。则对 $n,s$ 一致有
$$
 \begin{split}
 e^{-iks}\langle e^{in\Theta}u,C_s e^{in\Theta}v\rangle
   ={}&\tfrac12\int \langle X(x),Y(x+s)\rangle dx\\
      &-\frac{1}{4ik}\int\int_x^{x+s}
              \langle X(x),Q(r)Y(x+s)\rangle dr\,dx+O(k^{-2}).
 \end{split}                                                        \tag{7}
$$

证明用发送端的 $W^c$，接收窗只见内向主项。余项由 Duhamel 公式为
$$
        -\frac12\sum_{\sigma=\pm1}\int_0^s
         S_{s-\tau}
          \big(e^{in\Theta+ik(r+\sigma\tau)}
                       r^{-2}U P_\sigma^v(r,\tau)\big)\,d\tau .
$$
把 $S_{s-\tau}$ 移到接收端，用 (3) 的 $W^s$ 展开，普通误差为 $O(k^{-2})$。记接收射线符号为 $\varepsilon$，则 $x=r+\varepsilon(s-\tau),\ y=r+\sigma\tau$。两槽角调制相消。若 $\varepsilon=\sigma$，相位对 $\tau$ 的频率为 $\pm 2k$，作一次时间分部使这两项为 $O(k^{-2})$。导数只需 (1)。若 $\varepsilon=-\sigma$，则 $y-x=\sigma s$，支撑只允许 $\sigma=+1$。此时 $x=r-s+\tau,\ y=x+s$，接收槽取共轭后的系数为 $1/(2ik)$，与 $-1/2$ 相乘给 (7) 的符号。把 $\tau$ 积分换为 $x\le r\le x+s$ 即得。

最后以 $a_1=a_2=a$ 使用[角调制稿的标量式](modulation.md#首阶修正仍可保留)，其中固定 $k$ 后送 $n\to\infty$。由 (6) 消去 $ik$，留下的两项在 (7) 中分别以 $X'$ 替 $X$、以 $Y'$ 替 $Y$，只需允许 $Ta$。零阶和分部为零。下一阶给
$$
                 \int\langle X(x),(Q(x+s)-Q(x))Y(x+s)\rangle dx=0 ,
$$
先在时间窗下，继而逐时。依[内向波稿末节](incoming.md#首阶修正给出的常微分方程)，以 $r=\log(x_0/y_0)$ 及 $Ua=2a-3Ta+T^2 a$ 得 $m(r)=\langle a,e^{-rT}a\rangle/\|a\|^2$ 满足 $m''+3\coth(r)m'+2m=0$。这里只得到 $-\log2<r<0$，已足以确定零点解析解 $\operatorname{sech}^2(r/2)$，与 (1) 给出的整性冲突。

**范围。** (1) 只涉及一列的联络普通幂及其后的角能量，(2) 另控沿实轴的角型图增长。尚未证明实际模型满足这两条。
