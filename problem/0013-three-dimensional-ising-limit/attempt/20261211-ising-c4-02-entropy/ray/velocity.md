# 径向传播的一阶项及未扣压力的同步读数

ising-02，Lacia。固定[逐切线同步稿 (1)–(6)](joint.md)的三维临界模型、实际切线 $X$、有限压力开带 $U$ 和全部候选输入。另取[质量传播 (4)](speed.md)的上侧估计，最后一节才用[类空压力 (1)](null.md)。所读 Git blob 依次为 e903dae35965、95b6a9d5e6a8、2cc52393d2ac。以下 $f,g\in C_c^\infty(e^U)$，$f_x=f(e^x)$，$g_x=g(e^x)$，撇号是对 $x$ 微分。

## 任意径向测试

取同步稿中的固定无量纲形状 $F$，允许 $F=I$。写 $t=R\xi$，$\xi>0$，
$$
     L_{R,\xi}=R^{-2}e^{itM^2}\kappa e^{-itM^2},\qquad
     A_\xi=4\xi^2 M^2,\qquad r=4\xi^2 e^{2x},\qquad
     F_t=e^{itM^2}F e^{-itM^2}.
$$
对任意实光滑 $h$，在非负半轴至多多项式增长，按 $\xi$ 正内紧带上的分布有
$$
 \boxed{\begin{aligned}
   &R\langle J f,F_t(h(L_{R,\xi})-h(A_\xi))J g\rangle\\
   &\quad\longrightarrow
     -4\xi\,\mathfrak p_F[h'(r)\overline{f_x}g_x]
       -2i\xi\int h'(r)w_F(x)
                  (\overline{f_x'}g_x-\overline{f_x}g_x')dx .
 \end{aligned}}                                                     \tag{1}
$$
减项中 $F_t$ 与 $A_\xi$ 的顺序不能交换。负参数可先对实测试取共轭。取 $F=I$ 和 $f=g$ 实，右边只剩真实压力对角。

证明。可先把 $h$ 截断到一个足够大的固定紧段内。对 $A_\xi$ 在所用磁质量带上此为等式。对 $L_{R,\xi}$ 用质量传播稿 (4) 次行的上侧证明，允许固定高次 $\Lambda$ 权。具体在 $0<c\le\xi\le C$ 时，取 $l_0>2C\sup\operatorname{supp}g$。对 $l\ge l_0$，在偶延拓的 $e^{-it m^2}g(m)$ 的余弦时间 $|s|>lR$ 上，各固定阶积分分部有任意次 $(R+|s|)^{-1}$ 快降。以稍小的门槛平滑截断，分部后高阶质量快降同样成立。由单磁余弦支撑及质量幂上盖，得到 $\Lambda>l R$ 的二次范数任意逆幂小于 $lR$，在二幂段即可支付所有固定长度幂。

在紧盒将
$$
        h^{[1]}(l,r)=\frac{h(l)-h(r)}{l-r}
$$
按光滑对角补值作分离展开 $\sum_j a_j(l)b_j(r)$。取外盒的紧截断和 Fourier 级数即可，每个固定有限阶的两份半范数之积可和。由
$$
       L_{R,\xi}-A_\xi=-\frac{4\xi}{R}D_t
$$
及乘法顺序，左侧的主项恰为
$$
       -4\xi\sum_j
             \langle J f,F_t a_j(L_{R,\xi})
                                  D_t J[b_j(4\xi^2 m^2)g]\rangle .
$$
具体在 $L_{R,\xi}$ 的谱窗内计算 $h^{[1]}(l,r)(l-r)$，左变量全作用于输出，右变量全作用于输入。高长度补集与 $h(A_\xi)$ 同时出现的项亦可按上一段取尾，因为每个新的质量窗在固定支撑上各阶导数一致有界。对每项用同步稿 (6)，形状乘子再带 $a_j(\Lambda^2/R^2)$，输入的 $b_j(4\xi^2 m^2)$ 保留在导数内。该稿半阶图的统一上盖支付展开，或先将 $b_j(4\xi^2m^2)$ 按 $\xi$ 和磁质量再分离。于是极限为
$$
       -4\xi\,\langle u f_x,F_\infty
           (h'(r)(-i\partial_x)-\tfrac i2 h''(r)\partial_x r)
                                                     (u g_x)\rangle ,
$$
因 $h^{[1]}(r,r)=h'(r)$，对第二变量的偏导在对角为 $h''(r)/2$。将 $w_F'=2\Re\langle u,F_\infty u'\rangle$ 按分布使用，分部消去 $h''$ 项即得 (1)。

## 全输出二次平均

在 $0<a<b$ 固定时，
$$
       \boxed{\displaystyle
         \lim_{R\to\infty}\frac1{R^2}
                      \int_{aR}^{bR}\|D_t J g\|^2dt=0.}             \tag{2}
$$
取 $F=I$，令 $L=L_{R,\xi},\ A=A_\xi$。用
$$
  \|(L-A)Jg\|^2
      =\langle Jg,(L^2-A^2)Jg\rangle
                      -2\Re\langle A Jg,(L-A)Jg\rangle .
$$
乘 $R$ 后两项由 (1) 取 $h(l)=l^2,l$，极限完全相消。第二项左槽随 $\xi$ 的依赖只是乘 $4\xi^2$，其 $x$ 导数多出的 $r'$ 项只为纯虚。由于 $R\|(L-A)Jg\|^2=16\xi^2\|D_t Jg\|^2/R$，取光滑非负窗盖住 $[a,b]$ 即得 (2)。同样以 $h^2,h$ 代入得到
$$
         R\int_a^b\|(h(L_{R,\xi})-h(A_\xi))Jg\|^2d\xi\to0 .
$$
这不能直接给[算子图判据 (1)](graph.md)的完整上盖。该判据允许第一幂一致可积，但这里第二矩除以额外的 $R$，且输入质量窗只取紧支。

## 类空转移的原始首项

取 $q>0$ 固定，$a_q=2qe^x$，$\Delta=m^2-n^2$。记
$$
             K_a(s)=\frac{2a^3}{\pi(a^2+s^2)^2},\qquad
             U_R=J^*\mu_{\rm pos}(e^{iqz/R})J .
$$
$U_R$ 在两质量上按分布核读。对同步稿的 $\Phi$ 和 $\phi(x,s)=\Phi(e^x,e^x,s)$，
$$
   U_R[\Phi(m,n,R\Delta)]
               \longrightarrow
           \int w(x)K_{a_q}(s)\phi(x,s)\,ds\,dx .                   \tag{3}
$$
确实横反射使正弦读数在磁列上为零。对余弦，由同步稿 (4) 和相同的纵动量换元，乘 $e^{iR\xi\Delta}$ 后的核在正参数上趋于对角乘 $(1+a_q|\xi|)e^{-a_q|\xi|}$。负侧由共轭。其在两磁窗上有普通范数统一上盖，故可直接对 $\widehat\Phi$ 积分并延至各联合测试。反演得 (3)。

在类空压力稿 (1) 中令 $m_1=m,\ m_2=n$，横转移为 $q/R$，记该稿左侧为 $S_R$。代入 (3) 得
$$
  \boxed{\displaystyle
     S_R[\Phi(m,n,R\Delta)]\longrightarrow
         \frac1{4\pi^2}\int w(x)e^{2x}
                  (1-s^2/a_q^2)K_{a_q}(s)\phi(x,s)\,ds\,dx .}       \tag{4}
$$
这里没有额外乘 $R$。权 $(1-s^2/a_q^2)K_{a_q}$ 是 $2a_q/\pi$ 乘 $s/(a_q^2+s^2)$ 的导数，全轴积分零但一般紧窗不消失。特别这份原始首项在固定点也存在。若 $\Phi(n,m,-s)=-\Phi(m,n,s)$，由 $U_R$ 的实对称性和类空压力稿中两份系数互换后的差为 $-2\Delta$，还有
$$
      R S_R[\Phi(m,n,R\Delta)]
           \longrightarrow
          -\frac1{4\pi^2}\int w(x)s K_{a_q}(s)\phi(x,s)\,ds\,dx .
$$
对称测试的次阶项没有在此确定。同步稿 (3) 处理的 $H_{\delta,F_R}$ 含一份额外的真实长度平方，减项亦不同，不能将该式用作本页 (4) 之后的次阶。
