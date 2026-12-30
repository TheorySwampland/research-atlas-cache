# 一份球内读数同时预测全部外球

ising-max-10，Lacia。用[逐质量支撑 (1)–(5)](slice.md)（85201c05）、[相切小片 (3)–(6)](cap.md)（3f8fd452）、[单阶选向 (3)–(8)](focus.md)（31d386cc）、[全阶 (1)](every.md)和[外球上盖 (1)](saddle.md)（7deed741）、02 [平面恢复 (1)–(2)](../../20261211-ising-c4-02-entropy/beam/plane.md)（Git blob 27a7880f）、t13y [单环 (3)–(5)][annulus]、[两球 (1)][radius]、[线性磁窗 (1)][harmonic]（research-task Git blob 0d5cfc64、a5bf11ca、c0c0df8d）所列候选输入。题定最近邻三维临界无限自由态的任意实际磁切线 $X$，$K_X(1)=1$。不使用共形协变。

## 外端也可用真读数

沿用 $n=j+1,\ h=h_X$。面积规范下取任意实单位 $j$ 阶球谐 $Y$，$X_{R,Y}=\int Y(\omega)X(R\omega)d\omega$。令 $\mathcal P$ 为条件到单位开球，$\mathcal P_{\rm lin}$ 投到该球内全部线性磁窗的二次闭包。置
$$
     T=T(R)=\frac n{\sqrt{R^2+n(R^2-1)}},\qquad
              C_j(1,R)=E[X_{1,Y}X_{R,Y}]\asymp
                        \frac{R^{-j-1}}n h(T)^2 .
$$
则常数对 $j,R\ge1$ 和 $X$ 共同，亦可含 $j=0$，
$$
 \boxed{\begin{aligned}
   \|\mathcal P_{\rm lin}X_{R,Y}\|_2
       &\asymp\frac{R^{-j-1}}{\sqrt n}\,\frac{h(T)^2}{h(n)},\\
   c\frac{R^{-j-1}}{\sqrt n}\,
         \frac{h(T)^2}{h(\max(T,n^{7/8}))}
    &\le\|\mathcal P X_{R,Y}\|_2\le
                     C\frac{R^{-j-1}}{\sqrt n}\, h(T).
 \end{aligned}}                                                     \tag{1}
$$
故 $R^2-1\lesssim n^{-3/4}$ 时第二行两侧同阶。任意固定分离倍率或更远时，全部球内读数相对所有线性磁窗有至少 $c n^{\delta_-/8}$ 的增益。一般半径的增益下盖为 $c\min(n^{1/8},n/T)^{\delta_-}$。这里 $\delta_-=\alpha-1/2>0$。$R=1$ 时球面本身由内逼近，允许等号。

实际上对每个大 $j$，令 $N=\sqrt j$。有共同常数 $b_0\gg1,\ \gamma>0$，对任取
$$
       b_0/N\le r\le N^{-1/2},\qquad d=\sqrt{r/N},\qquad M=N/d
$$
可取一份实球内读数 $A$，$\|A\|_2\le1$，使 $\ell_Y(A)\asymp N/h(M)$，并同时有
$$
 \boxed{\qquad
       E[A X_{R,Y}]
            =\ell_Y(A)\, C_j(1,R)
                    \left(1+O\big(N^{-\gamma}+(T/M)^2\big)\right),
                    \qquad R^2-1\ge1/n .
        \qquad}                                                     \tag{2}
$$
$\ell_Y$ 是第 $j$ 阶远磁矩。由此同一枚读数在所有 $T=o(M)$ 的半径上相对误差一致趋零。$A$ 不要求是最优 Riesz 代表。(2) 只在 $T$ 小于 $M$ 足够多时给出正下盖。

## 线性预测

单位球面读数本身给第一行下界，由两球稿 (1)。球面窗在二次范数中可从内部磨光逼近，由 $2\beta<2$ 时的面上局部可积上盖。$R^2-1<1/n$ 时条件期望收缩已给相反方向。其余令
$$
               J(u)=\int V_j(Rm)I_j(m\sqrt u)\,d\rho_X(m) .
$$
由逐质量稿 (3)，外读数与球内磁点的协方差为
$[8\pi^2 R^{-j-1}/(2j+1)]H_Y(x)J(|x|^2)$，
其中 $H_Y$ 为相应的实心齐次多项式，$J(1)\asymp h(T)^2$。对 $u\in[0,1]$，
$$
          0\le J(u)\le J(1),\qquad
          0\le J'(u)\le C T^2 h(T)^2/n\le C n h(T)^2 .
$$
事实上逐质量稿 (4)–(5) 和 $I_j(m)V_j(m)\le1$ 给
$$
         V_j(Rm)I_j(m)\le C e^{-c m/T},\qquad R^2-1\ge1/n,
                                                                    \tag{3}
$$
再用质量累计界和滑动幂。

将球内 $H_Y(x)J(|x|^2)$ 在外侧续成 $Y(x/|x|)J(1)$ 乘 $[1,1+1/n]$ 上从一到零的线性截断，记合成者为 $q$。则
$$
            \|\nabla q\|_2^2+n^2\|q\|_2^2\le C n h(T)^4
$$
由角梯度平方积分 $j(j+1)$ 及径向积分直接得到。用线性磁窗稿的三维 $\widehat K_X(p)\gtrsim h(n)^2/(n^2+|p|^2)$，对任意球内线性窗配对作 Cauchy 即得 (1) 第一行。

## 制备一枚读数

在 $(t,\ell y)$ 平面片中沿用单阶稿的
$$
   t=1-4/N^2,\quad \ell=1/N,\quad U=X_\ell,\quad B=\sqrt{Nr},
        \qquad D=\sqrt r/h_U(1/d),\quad h_U(w)=h(Nw)/h(N).
$$
取相切小片稿的正反推进平均真空波 $\xi$，$F=P_1\xi$，这里 $P_1$ 为条件到真面单位方片。记
$$
          \epsilon=\frac{\sqrt{\log(2/r)}\,r^{5/4+\kappa/2}}
                                            {\sqrt{h_U(1/r)}} .
$$
由单环 (3)、(4) 和全阶稿的计费，$F-\xi$ 的范数及平面首项 $E=\lambda_F-\mathcal L\xi$ 的 $\dot H^{-1/2}$ 范数至多 $C\epsilon$。而且
$$
  \|(1-P_L)(F-\xi)\|_2\le C\epsilon L^{-1}\quad(L\ge1),\qquad
        \sqrt N h_U(1/d)\epsilon\le C N^{-\gamma}.                   \tag{4}
$$
前者用 $\sqrt{\log(2L/r)}L^{-1/4}\le C\sqrt{\log(2/r)}$ 和 $h_U(1/L)\lesssim1$，后者用 $r\le N^{-1/2}$。大 $b_0$ 可后定。单阶稿的 $G=S_v F$ 取 $v=(\cos\omega,\sin\omega),\ |\omega|\le c_0/(Nr)$，$\widetilde H_v$、$H_v$ 同该稿。该稿 (3)–(6) 仍一致，长相位的误差是 $C/(Nr)$，取 $b_0$ 大即可。特别在整个小弧上
$$
   \operatorname{Re}(\mathcal L\xi)(\widetilde H_v)\ge c D,
      \quad |(\mathcal L\xi)(\widetilde H_v)|\le C D,\qquad
                 \|S_v\xi\|^2\le C r/N .
$$

用逐质量稿 (1) 记 $F$ 在质量 $\mu$ 的单磁截面分布为 $u^F_\mu$，$\xi$ 的相应分布为 $u^\xi_\mu$。前者支在单位方片，后者支在 $C c_1 r$ 盘，由小片稿的余弦波，$c_1$ 是模板的小支撑常数。对正质量的有限传播也可直接用波方程的锥内能量，在能量中加非负的 $\mu^2|u|^2$ 项，再将点源磨光撤去。写
$$
       a(\mu,p)=\widehat u^F_\mu(p)-\widehat u^\xi_\mu(p),\qquad
       E_\mu(p)=\sqrt{|p|^2+\mu^2}.
$$
由平面恢复 (2) 及 (4)，
$$
  \int |a|^2\frac{d^2p\,d\rho_U(\mu)}{E_\mu(p)}\le C\epsilon^2,\qquad
  \int_{\mu\le u}|a-\widehat E|^2\frac{d^2p\,d\rho_U(\mu)}{E_\mu(p)}
                         \le C\epsilon^2 u^{2\eta} h_U(u)^2
                      \quad(0<u\le1).                              \tag{5}
$$
这是把全物理低质量估计投到单磁列。不能将第一条的常数直接用在任意小的质量段。

## 同一方向的所有质量段

对 $m=N\mu$ 定义
$$
 \begin{aligned}
     L_{\mu,v}(y)
       &=\int\chi(b)e^{-iNv\cdot b} H_v(y+b)
           \frac{I_j(m\sqrt{t^2+|y+b|^2/N^2})}{I_j(m)}\,d^2b ,\\
      H_v(z)&=(t+i v\cdot z/N)^j .
 \end{aligned}
$$
在 $y$ 上乘固定光滑截断，在单位方片附近为一，支撑取到对全部 $b$ 仍有 $t^2+|y+b|^2/N^2<1$。$L_{0,v}$ 是带同一截断的 $\widetilde H_v$。对每个固定 $k$ 有
$$
 \begin{aligned}
  |\widehat L_{\mu,v}(p)|
      &\le C_k(1+\mu/N)^{2k}(1+|p-Nv|)^{-k},\\
  |\widehat L_{\mu,v}(p)-\widehat L_{0,v}(p)|
      &\le C_k(\mu/N)^2 (1+\mu/N)^{2k}(1+|p-Nv|)^{-k}.
 \end{aligned}                                                       \tag{6}
$$
确实抽去载频后，$H_v$ 的余幅在所用紧集的各阶导数有界。逐质量稿 (5) 关于半径平方每求一次导付 $C\mu^2$，内层对 $y$ 的每个非零导数至多 $C/N^2$。减一的零阶亦有 $C\mu^2/N^2$，得 (6)。

令
$$
     Q_v(\mu)=\int(1+|p+Nv|)^{-8}
                              |a(\mu,p)|^2\frac{d^2p}{E_\mu(p)} .
$$
取单阶稿的角平均。权的角平均至多 $Cr$，对 $a-\widehat E$ 和 $\widehat E$ 同样适用。由 (5)，可与单阶稿的好方向**同时**选到
$$
 \begin{gathered}
   \int_{\mu\le u} Q_v(\mu)\,d\rho_U(\mu)
              \le C r\epsilon^2 \min(1,h_U(u)^2)\qquad(u>0),\\
   \|S_v F\|_2\le C\sqrt{r/N},\qquad
      |E(\widetilde H_v)|\le C\sqrt{Nr}\epsilon .                    \tag{7}
 \end{gathered}
$$
具体把 $Q_v$ 全积分、$\widehat E$ 的同权 $d^2p/|p|$ 积分，以及 $a-\widehat E$ 对 $u=2^{-l}\le1$ 的同权截断积分除以 $h_U(u)^2$ 后求和。总平均至多 $Cr\epsilon^2$，因 $\sum_l 2^{-2l\eta}<\infty$。对 $\widehat E$ 再用 $1/E_\mu(p)\le1/|p|$ 和质量累计。两幂间靠滑动幂；与单阶稿 (3)–(4) 共用 Markov 界。这一步使选择不依赖外球半径。

## 主项和误差

记 $w_R(\mu)=V_j(RN\mu)I_j(N\mu)$，$u=T/N$。有
$$
          w_R(\mu)\le C e^{-c\mu/u},\qquad
          \int w_R\,d\rho_U\asymp h_U(u)^2 ,
                                                                    \tag{8}
$$
由 (3) 和两球稿 (1)，因 $d\rho_X(m)$ 在 $\mu=m/N$ 的推前为 $h(N)^2d\rho_U(\mu)$。利用 (6) 作 Cauchy，
$$
   |(u^F_\mu-u^\xi_\mu)(L_{\mu,v})|
           \le C(1+\mu/N)^{C'}\sqrt N\, Q_v(\mu)^{1/2}.
$$
这里双线性配对使 $+Nv$ 出现在 $Q_v$。按 $\mu\le u$ 和 $2^l u<\mu\le2^{l+1}u$ 分段，用 (7)–(8)，$u\lesssim N$，得
$$
   \int w_R |(u^F_\mu-u^\xi_\mu)(L_{\mu,v})|d\rho_U(\mu)
         \le C\sqrt{Nr}\epsilon\, h_U(u)^2
         \le C N^{-\gamma} D h_U(u)^2 .                             \tag{9}
$$

真空波的 Fourier 振幅至多 $D$，与零质量值之差在 $|p|\ge N/2$ 时至多 $CD r\mu^2/N$，用 $|\tau|\le Cr$ 及 $E_\mu-|p|\le 2\mu^2/N$。其余用 $2D$ 及 (6) 的快降。由 $d^2=r/N\ge b_0/N^2$，
$$
  |u^\xi_\mu(L_{\mu,v})-(\mathcal L\xi)(\widetilde H_v)|
          \le C D(1+\mu/N)^{C'}\big((d\mu)^2+N^{-2}\big).
$$
对 (8) 的权积分，相对于 $D\int w_R\,d\rho_U$ 的误差至多 $C((du)^2+N^{-2})$。又 $du=T/M$。结合 (7)、(9)，必要时缩小 $\gamma$，得到
$$
 \frac{\int w_R\,u^F_\mu(L_{\mu,v})\,d\rho_U}
      {\int w_R\,d\rho_U}
       =\lambda_F(\widetilde H_v)
                  + O\left(D(N^{-\gamma}+(T/M)^2)\right).             \tag{10}
$$

## 回到原球

取最高权 $Y_+$ 对应 $((e_0+i v)/\sqrt2)^{\otimes j}$。由逐质量稿 (2) 和小片稿末节，(10) 左边乘
$2^{-j/2}/(a_j g_X(\ell))$ 就是 $E[G X_{R,Y_+}]/C_j(1,R)$，右边主项乘同一量为 $\ell_{Y_+}(G)$。其模可比 $\sqrt r/h(M)$。按单阶稿 (8)，投到与这个双线性配对匹配的有号 $j$ 角频后，读数范数至多 $C\sqrt r/N$，而两份配对不变。

转到指定实 $Y$ 的操作可同时用于全部 $R$。事实上 $X_{R,Y}$ 的球内预测和 $\ell_Y$ 的 Riesz 代表都是从同一个实自旋 $j$ 到球内二次空间的交织。按旋转群正交分解，在第 $j$ 等型空间写成球谐因子张量重数空间。只取上段读数在共轭最高权这一格的重数向量，模长至多上段的范数。乘相位使主项为正，再取实部并张上指定实 $Y$。配对变为同相位后的实部，误差不增。按 $N/(C\sqrt r)$ 放大，即得 (2)。

最后若 $R^2-1\ge1/n$，取 $M=\max(N^{7/4},C_0 T)$，$C_0$ 足够大，但须 $M\le N^2/\sqrt{b_0}$。此时 $r=N^3/M^2$ 合法，且 (2) 给正下盖。若超过上限则 $T\asymp n$，线性窗已足够。$R^2-1<1/n$ 和有界 $j$ 同理用线性读数。再用外球上盖稿 (1) 得 (1) 第二行。这里没有从 $\ell_Y$ 的范数下盖推断其最优代表的质量列平坦，也没有得出不同切线间的同律。

[annulus]: https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/annulus.md
[radius]: https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/radius.md
[harmonic]: https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/harmonic.md
