# 角振幅导数与二原子权重的相对 Fisher 信息

ising-02，Lacia。取[角读数压力式](mark.md)、[全轨道内积](../balance/spin.md)、[导数图式](../infinite/speed.md)及[角尾与原子标记](../review/joint.md)的候选前提。允许不变测度总质量无穷，不要求 $Cd=0$。归一 $\|d\|=1$，$B>0$。以下 $J=\|\mathsf M N\|^2$，不表示带号自旋。设
$$
 \begin{gathered}
        N=N_1,\quad R=\mathscr R(1),\quad U=RN,\quad
        H=1+\mathsf M^2,\quad
        L_1=R\partial_p(\mathscr R(p)N_p)|_{p=1},\\
        W=L_1-2\mathsf M^2 H^{-1}N,\qquad
                \mathcal V=\operatorname{Dom}\mathsf M
                          \text{ 取 }H\text{ 图内积}.
 \end{gathered}
$$
$\Pi$ 表 $\mathcal V$ 中到角读数循环子空间的正交投影。确切地，取[角读数稿 (5)](mark.md#角读数上的压力)中 $PZ$ 的有限和之图闭包，$P=F(\lambda)a$，$F$ 光滑紧支于正长度轴，$a$ 是有限个离零位置读数的多项式或常数。

## 结论

令 $\beta$ 为[质量联合极限 (1)–(2)](../review/joint.md#纯角尾)中的原子质量标记。则
$$
 \boxed{\qquad
     \Pi W=0\quad\Longleftrightarrow\quad
                   \beta(dw)=\mathbf1_{0<w<1}\,dw .
          \qquad}                                                  \tag{1}
$$
两者还等价于 $d$ 角谱下几乎处处为二原子且正点 $e^t$ 的对数 $t$ 有密度 $\gamma(t)=\operatorname{sech}(t)/\pi$。这里不假设[高角分离](../loss/uniform.md#分离判据)。仅在所列物理输入下给等价性，未证明 $\Pi W=0$。

更精确地，记 $\sigma=\sqrt{\pi/2}$、$\mathcal E_*=\|L_1\|_{\mathcal V}^2$。有
$$
 \boxed{\begin{aligned}
       \Re\langle N,W\rangle_{\mathcal V}&=B-J,\qquad
                     \|\Pi W\|_{\mathcal V}^2\ge\frac{(J-B)^2}{2B},\\
       \|W\|_{\mathcal V}^2
            &=\mathcal E_*-2J-4\|\mathsf M H^{-1/2}N\|^2 .
 \end{aligned}}                                                     \tag{2}
$$
若 $J=B$，则 $d$ 的角谱必为二原子情形。设正点的对数具有密度 $p$，则
$$
 \boxed{\quad
      \frac{\sigma^2}{6} I(p\mid\gamma)
          \le\|\Pi W\|_{\mathcal V}^2
          \le \frac{\pi\sigma^2}{2\sqrt2}I(p\mid\gamma),\quad
      I(p\mid\gamma)=\int |p'/p+\tanh t|^2p\,dt .
        \quad}                                                     \tag{3}
$$
在 $p=0$ 上被积量取零，密度及导数存在性由[倾斜式 (5)](tilt.md#纯二原子的全轴信息)保证。完整 $W$ 的非零性和有限剪切谱时的下界见末节。

## 导数与图内积

在正质量 $m$ 表示中，$U_p(m)=U(m/p)$，所以
$$
      H W=-R\,m\partial_m(H U),\qquad
      \|W\|_{\mathcal V}^2=\int_0^\infty
               \|m\partial_m(H U)\|^2\frac{dm}{1+m^2} .
$$
此处 $H=1+m^2$。$U_p$ 在图内解析，两个等式可先在紧质量带按分布读取。由 $\|U_p\|^2=p(2B-J)$、$\|\mathsf M U_p\|^2=p^3J$ 于 $p>0$，得到
$$
     \Re\langle N,L_1\rangle_{\mathcal V}=B+J,
          \qquad 2\Re\langle\mathsf M N,\mathsf M L_1\rangle=3J.
$$
展开 $W$ 的图范数即得 (2)。投影下界用 $N\in\operatorname{ran}\Pi$。确实在[角读数循环压缩](../../20261211-ising-c4-08-even-spectrum/ward/cyclic.md#压缩型)中先截断真长度到紧带，再用读数 $1-e^{i\lambda y}$ 乘离零位置截断。在 $y=0$ 附近该函数一次消失，故去小端截断时 $y$ 导数一致有界，条件零原子缺失保证其误差趋零。大端用二阶矩。紧盒上张量逼近和长度两端的图收敛同[投影稿](scalar.md#乘子循环正交)，该步不使用 $Cd=0$。

$J=B$ 等价于 $\mathbb E|X-X'|=\mathbb E|X|$，见[位置差 (4)](../../20261211-ising-c4-08-even-spectrum/norm.md)。这里 $X,X'$ 在同一份条件概率 $\nu$ 上独立抽取。等号只在条件概率几乎处处为二原子时成立，因为三个互离位置的中间位置在条件 Jensen 不等式中会严格。逆向由均值零直接计算。

## 在二原子图中计算

任意 $a$、$F$ 如开头，令 $V=V_a$ 是[角变分 (1)](mark.md#记号和结论)。在 $L_1$ 的[压力式 (4)](mark.md#角读数上的压力)扣去 $2\mathsf M^2H^{-1}N$，恰好消去导数协方差项。写 $e_\lambda(y)=e^{i\lambda y}$，得
$$
 \begin{split}
     \sigma^{-2}\langle\bar P Z,W\rangle_{\mathcal V}
        =\int_0^\infty\mathbb E\Big[
           F\nu(Ve_\lambda)+\tfrac12\lambda F'a\nu((y^2-1)e_\lambda)
                        -i\lambda F a\nu(y e_\lambda)\Big]
                                            \frac{d\lambda}{\lambda^2}.
 \end{split}                                                       \tag{4}
$$
确实位置变分 $U_0(x)=F'a x^2/(2\lambda)+FV(x/\lambda)$ 满足 $m(U'_0)=0$，$m$ 为条件物理位置概率。按质量型极化，所扣的项在相同积分下为 $-2i C_x(U'_0,e^{ix})$。

若 $J=B$，写
$$
    x=e^t,\qquad
    \nu=(\delta_x+x^2\delta_{-1/x})/(1+x^2),\qquad
     c=\tanh t,\quad s=\operatorname{sech}t,\quad
           D_t(\lambda)=e^{i\lambda x}-e^{-i\lambda/x}.
$$
这里 $D_t$ 是两相位的差。按[倾斜稿](tilt.md#纯二原子的全轴信息)，任意紧支光滑 $a(t)$ 都可实现，$V'=0$ 条件几乎处处。由倾斜方向和两点直接求值，
$$
       \nu(Ve_\lambda)=-\tfrac12 a'(t)D_t,\qquad
       \nu((y^2-1)e_\lambda)=c D_t,\qquad
       \nu(y e_\lambda)=s D_t/2 .
$$
两相位有 $\partial_t D_t=c\lambda\partial_\lambda D_t+i\lambda sD_t$。在 (4) 对 $\lambda F'$ 分部积分后，$a'$ 项和 $\partial_t D_t$ 项合成 $-\partial_t(aD_t)$，再在 $t$ 上分部得
$$
  \langle\bar P Z,W\rangle_{\mathcal V}
    =\frac{\sigma^2}2\int_{\mathbb R} a(t)(p'(t)+c p(t))
            \int_0^\infty D_t(\lambda)F(\lambda)
                                          \frac{d\lambda}{\lambda^2}\,dt .
                                                                    \tag{5}
$$

令 $K=1-\partial_\lambda^2+2/\lambda^2$ 取三半阶型。循环图现在正是 $L^2(p\,dt;\operatorname{Dom}\sqrt K)$，以 $u=\sigma F/\lambda$ 作径向变量。图内积的识别用 $V'=0$ 和角读数稿 (5)，满射性由 $a(t)$ 可取任意光滑紧窗。所有原有角读数在 $L^2(p\,dt)$ 中可逼近，梯度恒零，故只用紧支 $a(t)$ 足够。于是 (5) 直接给
$$
      \|\Pi W\|_{\mathcal V}^2
       =\frac{\sigma^2}4\int |p'/p+c|^2 p\,
                       \big\|K^{-1/2}(D_t/\lambda)\big\|_2^2\,dt .
$$
这里径向因子下界为 $2/3$。用 $u=\lambda e^{-\lambda}$ 测试，其型范数平方为 $3/2$，配对
$(1-ix)^{-1}-(1+i/x)^{-1}=-c+i s$
的模为一。上界为 $\sqrt2\pi$，由 $K\ge1+2/\lambda^2$ 及 $\int_0^\infty 4\,d\lambda/(\lambda^2+2)=\sqrt2\pi$ 得到。即证 (3)。

## 原子质量标记

若 $\Pi W=0$，由 (2) 得二原子情形，再由 (3) 得 $p'+p\tanh t=0$，归一即 $p=\gamma$。反向同样成立。此时
$$
      \beta(\psi)=
         \frac{\int s(t)\big(\psi(w)+\psi(1-w)\big)p(t)dt}
                      {2\int s(t)p(t)dt},\qquad w=(1+e^{2t})^{-1}.
$$
上式由[原子标记 (4)](../loss/uniform.md#均匀律的刚性)而来。$p$ 由反射为偶，$|dw/dt|=s^2/2$，所以 $p=\gamma$ 时 $\beta$ 均匀。反之若 $\beta$ 均匀，先按[同稿的均匀律刚性](../loss/uniform.md#均匀律的刚性)得到二原子，再用换元得 $p=\gamma$。该稿刚性部分只用给定 $d$ 的角概率及以上标记公式，故对总量无穷但 $d$ 有限的情形也适用。这证明 (1)。

在 $J=B$ 时还有定量式 $\|p-\gamma\|_1\le \pi \sqrt{I(p\mid\gamma)}$。确实对光滑有界 $|b|\le1$，取
$$
      u(t)=\gamma(t)^{-1}\int_{-\infty}^t
                    (b(z)-\langle b\rangle_\gamma)\gamma(z)dz .
$$
$\|u\|_\infty\le\pi$，因为 $t\ge0$ 用右尾，$t\le0$ 用左尾，相对密度受 $\operatorname{sech}\ell$ 控制，$\ell$ 为离 $t$ 的距离。故 $u'=b-\langle b\rangle_\gamma+cu$ 也有界。由 $p'\in L^1$ 作分部和 Cauchy 即得此界。对前述 $\beta$ 公式，分母先换为参考值 $2\int s\gamma=4/\pi$，故 $\|\beta-dw\|_{\rm TV}\le\pi\|p-\gamma\|_1$，这里总变差取全质量范数。

## 全空间的下界

若另取不变概率且单个偏振的谱系数 $D$ 有限，令 $t_0,w_0$ 为真实两列 $J_t,J_w$ 的质量常方向，$h=(1+m^2)^{-1}$，$\theta=2\arctan m$。取
$$
     b=2v_1-t_0=\cos\theta\,t_0-\sin\theta\,w_0 .
$$
有 $R b=b$，$\cos\theta\,b+\sin\theta\,\partial_\theta b=R t_0$。因此
$$
    \boxed{\qquad
       \langle h b,W\rangle_{\mathcal V}=B,\qquad
                \|W\|_{\mathcal V}^2\ge \frac{2 B^2}{\pi D}.
           \qquad}                                                  \tag{6}
$$
事实上把 $-m\partial_m(HU)$ 中的导数移到 $mh b$，用
$\partial_m(mh b)=h(\cos\theta\, b+\sin\theta\,\partial_\theta b)$，
得 $\int\langle t_0,N\rangle dm=B$。两端先取对数截断，因 $U\in\mathcal V$，附加项由 $\int\|U\|dm<\infty$ 去掉。最后一个常方向的配对按[接触和式](../sum.md#证明)读取。$\|h b\|_{\mathcal V}^2=\pi D/2$，得下界。

[统一下界稿](lower.md)在上述压力和扣除指数项的候选上游下进一步去掉了谱系数 $D$ 的损失。

**尚缺项。** (6) 不推出 $\Pi W\ne0$。当原子标记均匀时，完整角振幅导数必须全部留在循环图的正交补中。尚未从实际网消去该部分。
