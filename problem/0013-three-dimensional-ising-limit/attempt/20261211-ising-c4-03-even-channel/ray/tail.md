# 两份剪切波的交叉位置尾

ising-max-03，Lacia。题定最近邻、单位耦合、精确临界、零场、无限体积自由态的任一实际磁切线 $X$。采用 02 [全偶首项 (1)][even]（`0c3350fb`，Git blob `03f8b99bb647`）、[正长度 (1)–(3)][zero]（`404f95dcc420`）、[两光线 (2)][vector]（`4c7ccc0e02be`）及 t16w [定值 (1)][contact]（`3a842bf31c1d`）和各自上游候选。只用这些稿的相关公式，未全链核验。用到的 $\rho_2([0,r])\asymp r$ 见 02 [取商 (1)][quotient]。实频率可异号，内积右线性。

## 结论

用 $M$ 表正质量，$J_t,J_w$ 为静止自旋二的两份剪切嵌入，各按 $d\rho_2$ 等距，$J_\ell$ 为逆质量迹标号。$U=(J_t+J_\ell/2)1$，$c$ 为全偶首项系数。写
$$
 \begin{aligned}
    Z&=J_t1=-J_\ell1/2\quad(\Lambda>0),&
    Z_p&=Z-J_t\frac{p^2}{M^2+p^2}+J_w\frac{Mp}{M^2+p^2},\\
    \nu(q)&=1-\mu(e^{iqx}),&
    F(p,q)&=p^{-2}c(\nu(p)Z_q),\\
    T_r&=\frac1r\mu\left(\frac{x^2}2-\frac{1-\cos(rx)}{r^2}\right),&
    B_X(r)&=\int_0^\infty\frac{r}{m^2+r^2}\,d\rho_{2,X}(m)
                  \asymp1,\qquad r>0 .
 \end{aligned}
$$
$\mu$ 是居中位置概率的交换表示，$\mu(x^2)=\Lambda^2$。$T_r\ge0$，两槽 $Z_p,Z_q$ 的奇点按 $\Lambda>0$ 理解。对 $p q\ne0$ 有
$$
 \boxed{\begin{split}
     \langle Z_p,T_r Z_q\rangle
                 &=B_X(r) K_X(p,q)+O(r^\eta),\qquad r\downarrow0,\\
     K_X(p,q)&=\frac{1+(p-q)^2 F(p,q)}{(p+q)^2},
       \qquad K_X(q,q)=\frac1{4q^2}.
 \end{split}}                                                       \tag{1}
$$
这里 $K_X(p,q)$ 专指双频率核。$p=-q$ 用连续延拓。$\eta>0$ 可取全偶首项的任一充分小余幂，误差在两变量离零紧段及所有实际切线上一致。特别 $K_X$ 为实正定核（允许零特征值），
$$
   |K_X(p,q)|\le \frac1{4|pq|},\qquad
   |1+(p-q)^2F(p,q)|\le\frac{(p+q)^2}{4|pq|}.                         \tag{2}
$$
这些都是逐切线结论。不必将 $B_X(r)$ 换成固定常数。若 $\rho_2=D\,dm$，则 $B_X(r)=\pi D/2$，对角给 $\pi D/(8q^2)$，与 [02 双动量 (1)][pair] 的 $3D/4$ 位置尾常数相容，因 $\int_{\mathbb R}(x^2/2-1+\cos x)x^{-4}\,dx=\pi/6$。

## 换轴后的测试波

取 $\mathscr R(s)$ 为 02 两光线稿的反射换轴，先横反射，再在自旋 $j$ 乘 $((s-iM)/(s+iM))^j$，实 $s\ne0$ 时自伴酉。用 $[\,\cdot\,]_\pm=J_t^*\pm iJ_w^*$。令 $Z_p$ 的有理两行是 $M/(M\mp ip)$，即把常行 $J_t1$ 也按质量分布暂时保留。则
$$
 \boxed{\quad
   \mathscr R(s)Z_p=
        \frac{(p-s)^2}{(p+s)^2}Z_{-p}
       +\frac{4ps}{(p+s)^2}Z_s
       +\frac{4s^2}{p+s}\partial_s Z_s .
 \quad}                                                             \tag{3}
$$
记右侧为 $W_{s,p}$。正行验证是将
$$
            \frac{M(M+is)^2}{(M+ip)(M-is)^2}
$$
按 $M/(M+ip),M/(M-is),iM/(M-is)^2$ 作部分分式；负行共轭。$p=-s$ 的极点可去，因为系数和的前两项相加为一，用 $Z_{-p}$ 在 $s$ 处的二阶带余 Taylor 式。$W_{s,p}$ 的常行仍为 $J_t1$。

在 $\Lambda>l$ 上，$Z_p$ 及其任意固定次参数导数按 02 正长度 (3) 的指数表达给
$$
            \|\mathbf1_{\Lambda>l} W_{s,p}\|
                      \le C l^{-1/2}e^{-c_0 l}.                    \tag{4}
$$
对 $s,p$ 的任意固定次导数也成立，参数在离零紧段中。确实可先对小复盘用同号支上的指数核，正负两项分别按 $|p|=\pm p$ 延拓，质量分母在实质量轴有共同下盖 $c(1+M^2)$。长度尾波用该稿 (3) 的两枚质量函数，固定阶导数的多项式长度因子由指数吸收。故
$$
               y_{s,p}=\nu(-q)W_{s,p}
$$
是普通向量，每个上述导数也如此，长度 $l<\Lambda\le2l$ 上至多付 $C\min(1,l^2) l^{-1/2} e^{-c_0 l}$。

(3) 只在随后的配对中使用。具体令 $Z_p^\delta$ 把常行替为 $J_t H_0(\delta M)$，$H_0(0)=1$，如 02 正长度 (1)。$\mathscr R(s)Z_p^\delta$ 和同样替换后的 $W_{s,p}$ 仅差
$(H_0(\delta M)-1)(\mathscr R(s)-1)J_t1$，普通范数趋零，因最后一列在 $M\ge1$ 是 $O(1/M)$。再乘 $\nu(-q)$ 后，正长度 $>C\delta$ 上替换后的 $W$ 已给真值，在小长度上常行正则化只付 $O(\delta^{3/2})$（$\nu$ 收两次长度幂），真值用 (4) 同样。故可取 $\delta\downarrow0$。左边与 $T_r$ 有关的配对，在固定 $r$ 下用 $0\le T_r\le\Lambda^2/(2r)$ 和同样的短端估计取极限。

## 小频率的一阶偶项

将 02 两光线 (2) 中第一频率取带号 $a$、第二频率取 $q$，$s=q+a$。与 $Z_p$ 配对，得
$$
 \begin{split}
   L(a)&=\left\langle Z_p,\frac{\nu(a)}{a^2}Z_q\right\rangle\\
       &=q^{-2}\langle y_{s,p},Z_a\rangle
                       +\langle Z_p,\mathcal E(a,q)\rangle ,\\
   [\mathcal E(a,q)]_+
       &=\frac{s iM}{(s+iM)^2(a-iM)(q+iM)} .
 \end{split}                                                        \tag{5}
$$
负行为共轭。$a=0$ 左边取 $\Lambda^2/2$，用 $\|\Lambda Z_p\|<\infty$ 及支配收敛。右边第二项也直接用两有理行读，去常行截断合法，因大质量时有理项 $O(M^{-3})$，小质量时有界。

令 $\Delta_r L=L(0)-(L(r)+L(-r))/2$。在 (5) 末项，$\Delta_r$ 后上盖 $C r^2(1+|\log r|)$。确实 $M<2r$ 上 $Z_p$ 的两行均为 $O(M)$，在 $2r\le M\le1$ 乘两行后的二阶导数至多 $C/M$，其余可积。第一项中把 $y_{s,p}$ 换为 $y_{q,p}$，在 $\Delta_r$ 后只差 $O(r^{3/2})$。对固定 $Z$ 用 (4) 和乘 $\nu$ 后的二阶导数即可；对 $Z_a-Z$ 用一次导数及 $\|J_t a^2/(M^2+a^2)-J_w Ma/(M^2+a^2)\|\le C\sqrt{|a|}$。于是
$$
  \frac{\Delta_r L}{r}
    =\frac1{q^2}\left\langle y_{q,p},J_t\frac{r}{M^2+r^2}\right\rangle
                            +O(\sqrt r).
$$
全偶首项给
$\|\mathbf1_{M\le u}(y_{q,p}-c(y_{q,p})U)\|\le C u^{1/2+\eta}$，
按 (4) 后的各长度片求和即可。对 $u\ge1$ 直接由质量上盖。故在上式内积用 $c(y_{q,p})U$ 替换 $y_{q,p}$，损失为 $O(r^\eta)$，逐质量二幂段用 $C u^{1+\eta}r/(r^2+u^2)$。由 $J_t^*U=1$ 得
$$
       \langle Z_p,T_r Z_q\rangle
                  =q^{-2}B_X(r)\,\overline{c(y_{q,p})}+O(r^\eta).   \tag{6}
$$

## 化为同一份核

$F$ 真实，因为楔实结构再合横反射保 $U,\nu(q),Z_p$，因此保留首项定义。由 t16w 定值 (1)，$F(p,q)=F(q,p)=F(-p,-q)$ 且 $F(-q,q)=-1/(4q^2)$。由 (4) 同样的估计，第二变量导数存在且共同连续，第一变量用对称。沿反对角微分，得到
$$
    c(\nu(-q)\partial_q Z_q)
                  =q^2(\partial_2 F)(-q,q)=1/(4q).
$$
将这些值代入 (3)，
$$
 q^{-2} c(y_{q,p})=
          \frac{(p-q)^2}{(p+q)^2} F(p,q)
              -\frac{p}{q(p+q)^2}+\frac1{q(p+q)}=K_X(p,q).
$$
由 (4) 和首项的连续性补齐 $p=-q$。在同一 $X$ 的任意有限频率表上，将正型 $T_r$ 的 Gram 矩阵除以 $B_X(r)$ 再取极限，给 (1)–(2)。

[even]: ../../20261211-ising-c4-02-entropy/tile/even.md
[zero]: ../../20261211-ising-c4-02-entropy/balance/zero.md
[vector]: ../../20261211-ising-c4-02-entropy/balance/vector.md
[contact]: ../../20261211-conformal-locality/ray/contact.md
[quotient]: ../../20261211-ising-c4-02-entropy/track/quotient.md
[pair]: ../../20261211-ising-c4-02-entropy/pairing.md
