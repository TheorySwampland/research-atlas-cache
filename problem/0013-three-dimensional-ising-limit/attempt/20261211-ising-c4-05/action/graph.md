# 标记乘子的能带交换与法向算子的图估计

**ising-05，条件证明。** 沿用[双色窗 (1)–(11)](color.md)的全部输入。另用[推进强极限 (1)–(2)](../boost/strong.md)及 07 [联合闭型 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/shell/form.md)和[交织 (1)](../../20261211-ising-c4-07-radial-comparison/shell/transfer.md)。本页加强 t16x [能带乘子 (1)、(6)](../../20261211-ising-kac-fold/mirror/weight.md)的频带次数并放宽测试。方法只用正磁窗比较及标记型，不用小时条件矩。固定实际磁切线。

## 结论

$\sigma=2p-2\in(0,1)$ 用双色窗稿的严格指数。$K$ 为标记非负生成元，$A$ 为物理非负生成元，$D^*D=A$，$I=D A^{-1/2}$ 在常数上补零，$Q_f=I^* f I$。任意有界 Lipschitz 位置权 $f$ 都保持 $\mathscr V=\operatorname{Dom}\sqrt K$。对 $N,T\ge1$，取 $v,w\in\mathscr E$ 各在 $K\le N,K\le T$ 的谱内，则
$$
 \boxed{\quad
   |\langle K w,f v\rangle-\langle \bar f w,K v\rangle|
            \le C_f(TN)^{(1-\sigma)/2}\|w\|\|v\| .
 \quad}                                                             \tag{1}
$$
这里及下文 $C_f=C(\|f\|_\infty+\operatorname{Lip} f)$。特别有下列算子范数界，
$$
 \boxed{\begin{aligned}
 \|[\sqrt K,f]\,(1+K)^{\sigma-1/2}\|&\le C_f,\\
 \|[\sqrt A,Q_f]\,(1+A)^{\sigma-1/2}\|&\le C_f,\\
 \|(L_f-Q_f A)(1+A)^{-1+\sigma}\|&\le C_f.
 \end{aligned}}                                                      \tag{2}
$$
先按有界能带解释，再取有界延拓。$L_f=D^* fD$ 在 $\operatorname{Dom} A$ 上有普通二次向量值。$R\ge 2N\ge2$ 时还有
$$
    \boxed{\quad
    \|\mathbf1_{[R,\infty)}(A)L_f\mathbf1_{[0,N]}(A)\|
                    \le C_f R^{-\sigma/2}N^{1-\sigma/2} .
    \quad}                                                          \tag{3}
$$
对每个 $\psi\in\operatorname{Dom} A$，置 $\tau=\sqrt2\epsilon$，$E_\epsilon=b+\epsilon^2a$，$g(y)=f(0,y)$。则
$$
 \boxed{\begin{aligned}
 \|\tau B_\epsilon L_f B_\epsilon^*\psi
       -(B_\epsilon Q_f B_\epsilon^*) E_\epsilon\psi\|
       &\le C_f\tau^\sigma\|(\tau+E_\epsilon)^{1-\sigma}\psi\|,\\
       \tau B_\epsilon L_f B_\epsilon^*\psi
                   &\longrightarrow G_g b\psi \quad\text{强收敛}.
 \end{aligned}}                                                      \tag{4}
$$
第一行的差作为整体只需 $1-\sigma$ 次能量。第二行对所有固定物理图向量，不要求 $\psi$ 限在紧能带。

## 两端不同能带时的跳跃尾

对 $r>0$ 置
$$
       a_N(r)=
         \begin{cases}r^{-1},&rN\le1,\\
                        N^{1-\sigma}r^{-\sigma},& rN>1.
          \end{cases}
$$
则
$$
   \int_{|x-y|\ge r}|w_x v_y|\,d\mathcal J
                  \le C\sqrt{a_T(r)a_N(r)}\,\|w\|\|v\| .            \tag{5}
$$
关键是两端要允许分别选择细网宽。不能将双色窗稿 (2) 直接当作正定核应用 Cauchy。

先限 $x,y$ 在同一半宽 $L\gg r$ 的大框，取大窗 $h=h_L^0$。有
$$
  \int_{\substack{x,y\in[-L,L]^2\\ |x-y|\ge r}}
       \frac{h_y}{h_x}|v_x|^2\,d\mathcal J
       \le C (s/r)^\sigma
                       \big(\mathfrak h(v)+s^{-1}\|v\|^2\big),
                   \qquad 0<s\le r.                                \tag{6}
$$
复核换参考。取双色窗稿单侧平方的紧区证明，以 $L$ 为单位，把各磁响应均除以 $h$。这样该稿 (7) 在固定紧框、以大窗为参考成立，所有常数与 $L$ 无关。对距 $d\in[r,CL]$ 的一档，令 $h_B$ 为蓝色细窗之和，则在红蓝有序对上
$$
       Q=\frac{h_B(y)/h_B(x)}{h_y/h_x}\ge c(d/s)^\sigma .
$$
当 $d$ 与 $L$ 在固定倍内时，可把 $d$ 换成固定小倍 $L$ 作同一比较。记 $P=h_y/h_x$。按[双色窗 (9)–(10)](color.md)，
$$
     B_P(v_x,v_y)+B_{PQ}(v_x,v_y)
       = B_1(\sqrt P\,v_x,v_y/\sqrt P)
                     + B_Q(\sqrt P\,v_x,v_y/\sqrt P)
       \ge (Q-1)^2 P |v_x|^2/(Q+1) .
$$
两份正和的代价分别为 $\mathfrak h(v)+C L^{-1}\|v\|^2$ 和 $\mathfrak h(v)+C s^{-1}\|v\|^2$。对 $s$ 必要时先减小固定倍，随机着色后按二幂档求和得 (6)。没有把大窗取极限当成一个普通二次向量。取 $s=\min(r,N^{-1})$，上盖为 $C a_N(r)\|v\|^2$。对 $w$ 另取 $\min(r,T^{-1})$。交换 $x,y$ 后，两个大窗权恰互为倒数，故乘积 Cauchy 给 (5)，随后扩大框。

## 全空间的乘法

对固定参考，也有以下较粗的全空间估计，
$$
       \int_{|x-y|\ge r}|v_x|^2\,d\mathcal J
             \le C\big(\mathfrak h(v)+(1+r^{-1})\|v\|^2\big).
                                                                    \tag{7}
$$
由 $|v_x|^2+|v_y|^2\le |v_x-v_y|^2+2|v_xv_y|$，积分后首项由原标记型和有界势支付，末项用[双色窗 (2)](color.md)取 $s=r$。特别
$$
       \int |f(x)-f(y)|^2|v_x|^2\,d\mathcal J
                    \le C_f^2(\mathfrak h(v)+\|v\|^2).
$$
确实 $r<1$ 时乘 $C_f^2 r^2$ 按二幂求和，余下用 (7) 在 $r=1$。光滑紧支权先对联合型的测试代数相乘，记录微分只乘 $f$，跳差多出的项已由上式支付。按型逼近，随后以等上盖、等 Lipschitz 常数倍的紧支光滑权逼近一般 $f$。记录微分和跳差两部分可用支配收敛，得到所述型域结论。

## 交换子

先取实 $f$，$\|v\|=\|w\|=1$，并令 $T\ge N$。因势和记录微分抵消，(1) 左侧为两个跳型之差。对 $|x-y|\le T^{-1}$，每一项保留一份跳差，另一端用
$$
    \int_{|x-y|\le T^{-1}} |f(x)-f(y)|^2 |v_x|^2\,d\mathcal J
                          \le C_f^2 T^{-1}
$$
及对 $w$ 的同式。由 (7) 乘上 $C_f^2 r^2$ 后求和即可，因两端的标记能量均至多 $T$。保留的跳差范数至多 $C\sqrt T$。故近区合计 $O(C_f)$。

其余先在各档展开，出现 $(f_x-f_y)(\bar w_x v_y-\bar w_y v_x)$，按 (5) 控制。$T^{-1}\le r\le N^{-1}$ 时每档至多 $C_f (Tr)^{(1-\sigma)/2}$，和至多 $C_f (T/N)^{(1-\sigma)/2}$。$N^{-1}\le r\le1$ 时每档至多 $C_f(TN)^{(1-\sigma)/2}r^{1-\sigma}$，和至多 $C_f(TN)^{(1-\sigma)/2}$。$r>1$ 的部分整体用 (5) 于 $r=1$ 即可。交换两槽及线性组合得 (1)。

## 开平方及求和

以 $\mathcal P_T$ 为 $K$ 的 $[T,2T)$ 频带，$T=2,4,\ldots$，首带 $\mathcal P_1$ 为 $[0,2)$。取 $X_{T,N}=\mathcal P_T [\sqrt K,f]\mathcal P_N$，在两个有界能带之间有
$$
      \sqrt K X_{T,N}+X_{T,N}\sqrt K
                             =\mathcal P_T[K,f]\mathcal P_N .
$$
右侧用 (1) 的型读数。除两端同为首带外，可用从零到无穷的 $e^{-u\sqrt K}(\cdot)e^{-u\sqrt K}$ 积分，给
$$
       \|X_{T,N}\|
                   \le C_f (TN)^{(1-\sigma)/2}/\sqrt{\max(T,N)} .
                                                                    \tag{8}
$$
双首带直接按 $\sqrt K$ 的截断范数。右乘 $(1+K)^{\sigma-1/2}$ 后，若 $T\ge N$，块范数至多 $C_f(N/T)^{\sigma/2}$，否则至多 $C_f(T/N)^{(1-\sigma)/2}$。两方向按二幂可和，给 (2) 第一式。由交织 $S_t I=I e^{-tA}$ 及其伴随，第二式是第一式的压缩。再用
$$
      L_f=\sqrt A Q_f\sqrt A,\qquad
      L_f-Q_f A=[\sqrt A,Q_f]\sqrt A
$$
即得末式。以上等式在 $\operatorname{Dom}A$ 上成立，因为 $f$ 保持 $\mathscr V$ 且 $I^*$ 将此域送入 $\operatorname{Dom}\sqrt A$。以 $\operatorname{Dom} A$ 的图核作逼近亦可。

对 $R\ge 2N$，限 $K$ 左槽在 $[R,2R]$、右槽在 $[0,N]$。由 (1)，将相应交换子块左右分别乘 $e^{-uK}, e^{uK}$ 后积分，得 $\|\mathbf1_{[R,2R]}(K)f\mathbf1_{[0,N]}(K)\|\le C_f R^{-(1+\sigma)/2}N^{(1-\sigma)/2}$。压缩后两端各乘半次物理能量，再在 $R$ 以上按二幂求和，给 (3)。最后在 (2) 末式用推进共轭并乘 $\tau$ 得 (4) 首行。$E_\epsilon\psi\to b\psi$ 于普通二次空间，[推进强极限 (1)](../boost/strong.md)应用到右端，给次行。
