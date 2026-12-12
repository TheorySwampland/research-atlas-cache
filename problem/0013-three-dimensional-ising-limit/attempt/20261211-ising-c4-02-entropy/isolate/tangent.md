# 两个相切截锥在盘模配对中的一阶下盖

ising-02（t17d），Lacia。沿用[偏心点稿 (1)–(5)](cap.md)的三维临界 Ising 模型、完整增广网、单条实际切线及上游候选输入。另用[切楔仿射群 (1)](../cap.md#截锥一侧的无条件计算)、[楔与平移](../../20261211-ising-kac-fold/modular/wedge.md)及 t16w [磁波图 (1)–(3)](../../20261211-conformal-locality/light/scalar.md)。四篇所读 Git blob 为 abb81122、71de8468、b5f69893、5064b929。这里只用时间反射和楔推进在实际网的实现。结果无需两侧截锥代数之交等于盘代数。

## 结论

用偏心点稿的 $d>0,\ \tau=cd,\ D_c=W_c^+\cap W_c^-,\ K=K_X$。令 $\psi_d=\Psi(id e_0)$，
$$
      Q=b(Y^2+\Lambda^2),\qquad q=\langle\psi_d,Q\psi_d\rangle .
$$
有
$$
 \boxed{\quad
     \liminf_{c\downarrow0}
           \frac{\Gamma_{D_c}(d)-K(2d)}{c}
                       \ \ge\ 4q .
       \quad}                                                       \tag{1}
$$
每个单侧截锥单独只给 $2q$。结合偏心点稿 (4)，
$$
 \begin{aligned}
 2L(d)-\frac{8P_X(2d,1/2)}{K(2d)}
    &\le \liminf_{\tau\downarrow0}
           \frac1{\tau}\log\frac{\Gamma_{D_c}(d)}{K(2d)}\\
    &\le \limsup_{\tau\downarrow0}
           \frac1{\tau}\log\frac{\Gamma_{D_c}(d)}{K(2d)}
                      \le 2(I(d)-L(d)).
 \end{aligned}                                                     \tag{2}
$$
这里比较同一条切线上远处的盘和两份截锥，点不随盘半径移动。未证明盘的导数存在。即使下界取等，也还需控制其与上盖之间的差。

## 第一槽的两份投影

令 $\mathcal H$ 为物理 Hilbert 空间，$S_A$ 为区域 $A$ 的 Tomita 算子。在 $\mathcal H\oplus\overline{\mathcal H}$ 上记
$$
    \Pi_A(\lambda)=\text{到 }
       \{(\xi,\sqrt\lambda\,\overline{S_A\xi}):
                       \xi\in\operatorname{Dom}S_A\}
                  \text{ 的正交投影},\qquad\lambda>0 .
$$
其第一对角块是 $(1+\lambda\Delta_A)^{-1}$。取 $\xi$ 为支在 $W$ 内的固定光滑紧支实时空窗磁波，$c$ 充分小时窗支在 $D_c$ 内。置 $v=(\xi,0)$，$A_{\pm,c}=\Pi_W-\Pi_{W_c^\pm}$，$A_{0,c}=\Pi_W-\Pi_{D_c}$。由图的包含，它们都是正交投影，且 $A_{\pm,c}\le A_{0,c}$。因此
$$
   \|A_{0,c}v\|^2\ \ge\
      \|A_{+,c}v\|^2+\|A_{-,c}v\|^2
                          -2\Re\langle A_{+,c}v,A_{-,c}v\rangle .    \tag{3}
$$
确实把 $\|A_{0,c}v-A_{+,c}v-A_{-,c}v\|^2$ 展开即可。用 $d\varpi(\lambda)=d\lambda/(\pi\lambda^{3/2})$，谱积分给
$$
       \int \|(\Pi_W-\Pi_A)v\|^2 d\varpi
                 =\|\Delta_A^{1/4}\xi\|^2-\|\Delta_W^{1/4}\xi\|^2.
                                                                    \tag{4}
$$
这是 $x^{1/2}=\int(1-(1+\lambda x)^{-1})\,d\varpi$。要证一阶相加，只须控制 (3) 中的交叉积分为 $o(c)$。

## 正向投影差沿推进逃出

取 $\omega=(\log\lambda)/(2\pi)$，$B=K_W$，令 $\mathcal J$ 为楔模共轭。直接由 $S_W=\mathcal J e^{-\pi B}$ 得
$$
  \Pi_W v=\left(r_\omega(B)\xi,\
                      \overline{\mathcal J m_\omega(B)\xi}\right),\qquad
  r_\omega(t)=\frac1{1+e^{-2\pi(t-\omega)}},\quad
  m_\omega(t)=\frac1{2\cosh(\pi(t-\omega))}.
$$
取 $U_c=e^{icQ}$，$\mathcal U_c=U_c\oplus\overline{U_c}$。因 $\Pi_{W_c^+}=\mathcal U_c\Pi_W\mathcal U_c^*$，
$$
          A_{+,c}v=(1-\mathcal U_c)\Pi_W v
                          +\mathcal U_c\Pi_W(1-\mathcal U_c^*)v .    \tag{5}
$$
第二项在每个固定 $\lambda$ 处都为 $o(\sqrt c)$，因 $\xi\in\operatorname{Dom}\sqrt Q$ 及 $|1-e^{ih}|^2\le C|h|$。$\mathcal J Q\mathcal J=Q$，故第二槽可将指数反号移入 $\mathcal J$ 后面。

在正 $b$ 空间用 $x=\log b$，重数空间记为 $\mathcal N=L^2(dk)\otimes\mathcal K$。于是
$$
       B=-i\partial_x,\qquad Q=e^x L_*,\qquad
                       L_*=Y^2+\Lambda^2
$$
在 $L^2(dx;\mathcal N)$ 上成立。写 $\widehat\xi(t)=\int e^{-itx}\xi(x)dx$，令
$$
                 v_\omega=\widehat\xi(\omega+i/2)
                     =\int e^{x/2-i\omega x}\xi(x)dx .
$$
后面的窗估计给 $e^{x/2}\xi(x)$ 在 $L_*^{1/2}$ 图内的一次、二次范数及任意固定多项式 $x$ 权。则
$$
 \boxed{\quad
   \begin{pmatrix}r_\omega(B)\xi\\ m_\omega(B)\xi\end{pmatrix}
       -\frac{\mathbf1_{\{x>0\}}e^{-x/2+i\omega x}}{2\pi}
                \begin{pmatrix}i v_\omega\\ v_\omega\end{pmatrix}
                \ \in\ (\operatorname{Dom}\sqrt Q)^2 .
       \quad}                                                       \tag{6}
$$
这里两项均写在普通空间，稍后再对第二槽取模共轭和共轭空间。

为证 (6)，两个 Fourier 卷积核依次为
$$
     \tfrac12\delta_0+
       \frac{i e^{i\omega x}}{4\pi}\operatorname{pv}\frac1{\sinh(x/2)},
      \qquad
            \frac{e^{i\omega x}}{4\pi\cosh(x/2)} .
$$
例如先对后一核用 $s=e^x$ 的 Beta 积分，前一核用同一主值积分或对乘子求导后反变换，常数由 $r_0(t)+r_0(-t)=1$ 固定。乘上 $e^{x/2-i\omega x}$ 共轭卷积后，分别扣去 $\mathbf1_{\{x>0\}}$ 乘 $i/(2\pi),1/(2\pi)$，剩余核在两端指数衰减，零处至多有点质量及局部主值 $1/x$。它们在 Hilbert 值二次空间上有界。扣去的阶跃卷积作用在 $e^{x/2-i\omega x}\xi$ 上等于从 $-\infty$ 到 $x$ 的积分，再减 $\mathbf1_{\{x>0\}}v_\omega$ 后由任意阶权控制二次范数。同样作用于 $L_*^{1/2}\xi$，即证所需加权范数。可以先将输入在 $x$ 上紧截断，再由上述估计和闭性取极限。

设 $h=\log(1/c)$。在 (6) 的首项乘 $(1-e^{icQ})/\sqrt c$，从 $x$ 换到 $x-h$ 后，除单位相位外得到固定波
$$
           \frac{i}{2\pi}e^{-x/2+i\omega x}
                                     (1-e^{i e^x L_*})v_\omega
$$
及截断 $\mathbf1_{\{x>-h\}}$。第二项同理，只是 $i$ 系数去掉，指数中换成 $-i$。由
$$
       \int_{\mathbb R}e^{-x}\|(1-e^{i e^x L_*})v_\omega\|^2dx
                         =\pi\|L_*^{1/2}v_\omega\|^2
$$
可在二次范数中撤掉截断。此式在每个谱点用 $\int_0^\infty |1-e^{is}|^2\,ds/s^2=\pi$。余项由 (6) 为 $o(1)$。$\mathcal J$ 与实推进酉对易，故在两槽中 $A_{+,c}v/\sqrt c$ 都是把固定波向 $x=h$ 平移，至多另乘单位相位及加普通范数趋零的余项。特别地
$$
      \lim_{c\downarrow0}\frac1c\|A_{+,c}v\|^2
                           =\frac1{2\pi}\|L_*^{1/2}v_\omega\|^2 .
                                                                    \tag{7}
$$

## 反向与积分

时间反射 $\mathsf T$ 保持 $W$，把 $W_c^+$ 换成 $W_c^-$，在两槽按反酉作用，且把实推进参数换成相反数。以 $\mathsf T\xi$ 重做 (5)–(7)，再施加时间反射，得到 $A_{-,c}v/\sqrt c$ 向相反方向平移的同类结论。所有固定波均在 $b>0$，该处的推进沿 $x$ 为普通平移。因此对每个固定 $\lambda>0$，
$$
                  c^{-1}\langle A_{+,c}v,A_{-,c}v\rangle\to0 .
                                                                    \tag{8}
$$
这只用相距 $2h$ 的两个固定二次波内积趋零。没有用时间反射在横向动量和自旋变量上的逐项表达。

为给 (8) 积分，先算 (7) 的积分。对 $\eta=\Delta_W^{1/4}\xi$，有
$$
        \widehat{(e^{x/2}\eta)}(\omega)
                          = e^{-\pi\omega/2-i\pi/4}v_\omega .
$$
这是 $x\mapsto x+i\pi/2$ 的移线，具体估计见下节。因 $d\varpi=2e^{-\pi\omega}d\omega$，Plancherel 给
$$
      \int\frac1{2\pi}\|L_*^{1/2}v_\omega\|^2\,d\varpi
                      =2\|\sqrt Q\Delta_W^{1/4}\xi\|^2 .
$$
另一方面，由偏心点稿 (3) 和本稿 (4)，实际积分为
$$
       \int \frac{\|A_{+,c}v\|^2}{c}d\varpi
         =\left\langle\eta,\frac{e^{2cQ}-1}{c}\eta\right\rangle
                       \ \longrightarrow\ 2\|\sqrt Q\eta\|^2 .
$$
固定一枚充分小的 $c_0>0$，用 $c_0$ 的有限值支配。故非负密度在 $L^1(d\varpi)$ 中收敛，证明可对密度和极限之较小者用支配收敛。反向同样成立。由两者之和支配及 (8)，交叉积分除 $c$ 后趋零。

## 低光向动量与移线

写 $\xi=\Psi(f)$，$f$ 是支于 $W$ 的实紧支光滑窗。$b=e^x$，在 $x+i\theta,\ 0\le\theta\le\pi/2$，
$$
     \xi(x+i\theta,k)
       =J\!\left[\widehat f\left(
            e^{-i\theta}\frac{m^2+k^2}{4b},\,e^{i\theta}b,\,k
                                     \right)\right].
$$
楔中有 $-u,v$ 的共同正下界，故前两项的相位模至多 $e^{-\epsilon\sin\theta(a+b)}$。分部积分给两项频率及 $k$ 的任意固定阶快降，在闭角段一致。对 $b\le1$ 用 $m=\sqrt b\,l,\ k=\sqrt b\,p$，所得 $l,p$ 函数是统一 Schwartz 族，对 $l$ 为偶。由单磁谱稿 (3) 后的长度图分片，$dk$ 积分后
$$
     \|\xi(x+i\theta)\|_{\mathcal N}\le C b^{\alpha/2},\qquad
     \|L_*^{1/2}\xi(x+i\theta)\|_{\mathcal N}
                          \le C b^{(\alpha-1)/2}.
$$
长度费用和横动量微分各多 $b^{-1/2}$，磁谱平方费用 $b^{\alpha-1/2}$，横动量体积为 $\sqrt b$。$b\ge1$ 时任意幂快降。以上估计也对任意固定阶 $x$ 导数成立。故 $e^{x/2}\xi$ 在所需图中可移线，且普通范数上的 $x+i\pi/2$ 值确为 $\eta$。后者也可直接由推进在实 $x$ 作平移、Fourier 变换后作上述移线验证。此处并未假设单磁质量谱有密度。

## 到偏心磁点

取偏心点稿的实窗 $\xi_\epsilon$，支撑都在某个固定 $D_{c_0}$ 内。对每个固定 $0<c\le c_0$，由 (4) 和偏心点稿的强点极限，两侧 $A_{\pm,c}(\xi_\epsilon,0)$ 在 $L^2(d\varpi;\mathcal H\oplus\overline{\mathcal H})$ 中有极限。关键是除以 $\sqrt c$ 后逼近误差仍一致小。事实上对两枚窗之差写 $\xi=\xi_\epsilon-\xi_{\epsilon'}$，则
$$
      \int\frac{\|A_{+,c}(\xi,0)\|^2}c\,d\varpi
        \le \frac1{c_0}\|\Delta_{W_{c_0}^+}^{1/4}\xi\|^2
                   \longrightarrow 0
$$
由 $(e^{2cQ}-1)/c\le e^{2c_0Q}/c_0$。反向同理。于是 (8) 的积分结论传至点极限。把 (3) 积分，先取点极限，两个平方项各由偏心点稿 (1) 给 $\Gamma_{W_c^\pm}(d)-K(2d)$。最后除以 $c$ 令其趋零，两项分别贡献 $2q$，得到 (1)。

此处没有为未涂抹的磁点指定普通 Hilbert 向量，也没有对两侧差投影的算子范数或盘与两截锥之间其余投影的阶数作结论。
