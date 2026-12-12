# 与二原子等号的定量距离

ising-02，Lacia。采用本端[二原子排除](../seam/connection.md)、[伸缩积分式](../balance/virial.md)、[有理接触和式](../sum.md)、[完整换轴](../balance/vector.md)与[同号动量式 (1)](../pairing.md)作为候选输入。固定伸缩不变概率，单个剪切谱有限。仍设 $Cd=0$ 于 $\mathcal V_A^*$，$d\ne0$。将应力波同时除以 $\|d\|$。单个偏振的剪切谱系数 $D$ 已随之重标，$D\ge1$ 由[三半阶约化](../../20261211-ising-c4-08-even-spectrum/ward/trace.md)的第一行得到。不作 $Cv_1\in L^2$ 或强对易假设。

## 结论

设 $Z=\sigma d/\lambda$，$\sigma=\sqrt{\pi/2}$，真长度为 $\lambda$。记 $N=\mu(1-e^{ix})Z$，$B=\langle Z,N\rangle=\pi/2$，$J_0=\|\mathsf M N\|^2$。存在绝对常数 $c>0$ 使
$$
       \boxed{\qquad J_0/B-1\ \ge\ c D^{-11}.\qquad}                \tag{1}
$$
若在[一般角矩](../../20261211-ising-c4-08-even-spectrum/helicity/slit.md#辅助长度波的真实位置尾)之外另有 $\mathbb E|X|^3=T_3<\infty$，可改为
$$
             J_0/B-1\ \gtrsim\ D^{-4}/T_3 .
$$
$X$ 为无量纲位置，条件概率为 $\nu=\nu_\omega$，先从 $d$ 的共同谱概率取 $\omega$，再按 $\nu$ 取样。第二个结论可与 [08 角三阶矩](../../20261211-ising-c4-08-even-spectrum/crest/moment.md)组合。上下界中的 $D$ 未归一时一律替换为 $D/\|d\|^2$。式 (1) 对旧稿的严格性给出相对间隙。尚无相反估计。

## 角型的一阶对易子

以下 $a(z)=\|\sqrt A z\|^2$，$\|z\|_{\mathcal V_A}^2=\|z\|^2+a(z)$。令 $F=\nu(g)$，$g$ 实光滑紧支，$\|g'\|_\infty\le C_0$，$L=1+\|g''\|_\infty$。以 $\Gamma$ 表 [08 的角梯度](../../20261211-ising-c4-08-even-spectrum/ward/cyclic.md#压缩型)。写
$$
        Q=\Gamma(F,F)=\nu((g'-a_1-b_1y)^2),\qquad
       a_1=\nu(g'),\quad b_1=\nu(yg'),\quad
       \epsilon=\|\sqrt Q d\| .
$$
有
$$
       \boxed{\quad
             \|[A,F]d\|_{\mathcal V_A^*}\lesssim (L\epsilon)^{1/2}.
             \quad}                                               \tag{2}
$$
常数可依赖固定的 $C_0$。由 $Q=\nu(g'^2)-a_1^2-b_1^2$ 及角梯度的正交扣除，
$$
              Q\le C_0^2,\qquad \Gamma(Q,Q)\lesssim L^2 Q .
$$
确实变分剖面可取 $(g'-a_1-b_1 y)^2$，差一个至多二次的多项式，不影响角梯度。其导数为 $2(g'-a_1-b_1y)(g''-b_1)$，$|b_1|\le C_0$。

由[二原子稿的非负二次式](../seam/connection.md#一个角型引理)，对 $K=i[A,F]$，
$$
   |\langle z,Kz\rangle|\le2\sqrt{a(z)}\|\sqrt Q z\|,\qquad
   |\langle z,Kv\rangle|\le
      2\big(\sqrt{a(z)}\|\sqrt Q v\|+\sqrt{a(v)}\|\sqrt Q z\|\big).
                                                                    \tag{3}
$$
第二式可对 $t z\pm e^{i\alpha}v$ 取差，选相位后将 $t>0$ 优化，几何平均项再由算术平均吸收。由 $Ad=9d/4$ 及二重对易子，对实光滑乘子 $h=h(Q)$，
$$
   a(hd)=\tfrac94\|hd\|^2+\|\sqrt{\Gamma(h,h)}d\|^2,
   \qquad \sqrt{a(hz)}\lesssim \|h\|_\infty\sqrt{a(z)}
                              +\|\sqrt{\Gamma(h,h)}z\| .
                                                                    \tag{4}
$$
第二个不等式只需 $h$ 支撑在谱的有限区间内。一个证明是写 $b=\|h\|_\infty>0$，$h=2b\sin H$，$H=\arcsin(h/(2b))$，则 $\Gamma(H,H)\lesssim b^{-2}\Gamma(h,h)$。对 $e^{\pm iH}z$ 使用非负二次式估计，得 (4)。光滑函数演算可先对多项式生成的实乘子在图上作指数展开，二次式给指数作用至多一次的图增长。再对一元紧支光滑函数用 Fourier 反演，故乘法法则、角梯度链式法则和指数界均保持。

取参数 $\eta>0$。对 $Q$ 作光滑平方和为一的分割 $h_0^2+\sum_{r}h_r^2=1$。低带 $h_0$ 支在 $Q\le2\eta$，其余按 $r=2^j\eta,\ j\ge0$ 支在 $r\le Q\le4r$，导数上界分别 $C/\eta,C/r$。可用重叠的固定光滑窗再按平方和开方归一。取 $\eta$ 固定时只需有限份。因 $[h,[K,h]]=0$，有
$$
      \langle z,Kd\rangle
             =\langle h_0z,K h_0d\rangle+\sum_r\langle h_r z,K h_r d\rangle .
$$
对高带 $r$，由 (4)，
$$
 \begin{aligned}
      \sqrt{a(h_r z)}&\lesssim Lr^{-1/2}\|z\|_{\mathcal V_A},
        &\|\sqrt Q h_r z\|&\lesssim \sqrt r\|z\|,\\
      \sqrt{a(h_r d)}&\lesssim L\epsilon/r,
        &\|\sqrt Q h_r d\|&\le\epsilon .
 \end{aligned}
$$
其中 $\|\mathbf1_{Q\ge r}d\|\le\epsilon/\sqrt r$。低带两行右侧换成 $r=\eta$ 时的值，在第一列分别再加 $C\|z\|_{\mathcal V_A},C$。对各带用 (3) 求和，得到
$$
     |\langle z,Kd\rangle|\lesssim
          (\epsilon+L\epsilon/\sqrt\eta+\sqrt\eta)\|z\|_{\mathcal V_A}.
$$
取 $\eta=L\epsilon$，零值时直接送 $\eta\downarrow0$，即得 (2)。

## 由同号间距控制角梯度

令 $X,X',X''$ 在同一 $\omega$ 上条件独立同分布。由[位置差公式 (4)](../../20261211-ising-c4-08-even-spectrum/norm.md)、[能量内积 (1)](../../20261211-ising-c4-07-radial-comparison/wave/gram.md)和[角边缘归一](../../20261211-ising-c4-08-even-spectrum/crest/energy.md)，
$$
     \delta:=\mathbb E|X-X'|-\mathbb E|X|
            =\mathbb E[\mathbf1_{XX'>0}|X-X'|]
            =\frac2\pi (J_0/B-1),\qquad \mathbb E|X|=2/\pi .
$$
同号表达用了无零原子，由[完整向量式 (1)](../balance/vector.md)作用于 $J_t$ 的接触截断而得。给定 $\omega$ 时正负两侧的一次绝对矩各等于条件总量的一半，故异号贡献恰为 $\mathbb E|X|$。有 $0\le\delta\le2/\pi$。记 $\tau(R)=\mathbb E[X^2\mathbf1_{|X|>R}]$。则对上节的 $F$，
$$
        \boxed{\quad \epsilon^2\lesssim R\delta+\tau(R)+L\sqrt\delta
                              \qquad(R\ge1).\quad}                 \tag{5}
$$

事实上 $6Q$ 是三份条件样本上，三列 $1,y,g'(y)$ 组成的行列式平方的条件期望。展开行列式或用 Gram 行列式即得。至少有同号的一对。按三种可能取上界后，记这对为 $x,z$，按 $|x|\le|z|$ 排序，剩余样本为 $y$。不加额外排序条件，对独立 $y$ 积分，
$$
 \begin{aligned}
  &\int |(x-z)(g'(y)-g'(x))-(x-y)(g'(z)-g'(x))|^2d\nu(y)\\
  &\hspace{18mm}\lesssim |x-z|^2+
                 (1+x^2)\min(1,L^2|x-z|^2).
 \end{aligned}
$$
第一项在 $|z|\le R$ 处至多 $R|x-z|$，其余至多 $z^2$。第二项另取 $H\ge1$。若 $|x|\le H$，则至多 $C H^2 L |x-z|$。若 $|x|>H$，也有 $|z|>H$，两次条件积分后用 $\nu(1+x^2)=2$，$\nu(|z|>H)\le H^{-2}$，得上界 $2 H^{-2}$。故取 $H=\delta^{-1/4}$ 即得 (5)，零值按极限。

利用[真实位置尾 (2)](../../20261211-ising-c4-08-even-spectrum/helicity/slit.md#辅助长度波的真实位置尾)，有
$$
                        \tau(R)\lesssim D R^{-1/3}.                \tag{6}
$$
这里保留 $D$ 依赖。该稿 (2) 的 $Z_1$ 尾常数可取 $C D$，因为同号式的右边线性含 $D$，一次参数差的长度范数受 $C\sqrt D$ 乘参数差控制。后一个估计来自[长度表达 (3)](../contact.md)的参考长度尾比较与同一算子范数 $\sqrt D$。取 $T=R^{-1/3}$，在 $T<\lambda<2T$ 上用 $Z=Z_1+v_1$ 和 $P_R=\nu(\{|y|>R\})$，则
$$
    \frac{\pi}{4T}\mathbb P(|X|>R)
         =\int_T^{2T}\|\sqrt{P_R} Z(\lambda)\|^2d\lambda
         \lesssim D(TR)^{-3}+D R^{-2}.
$$
因为 $P_R\le R^{-2}$、$\|v_1\|^2=\pi D/2$。故 $\mathbb P(|X|>R)\lesssim D R^{-7/3}$，按二幂带求和得 (6)。

## 真长度上的解核

令
$$
     v_c=\sigma d\,(1-(1+\lambda)e^{-\lambda})/\lambda,
         \qquad w=v_1-v_c .
$$
由径向约化及 $Z_1=Z-v_1$，$w$ 满足 $(1+\mathsf M^2)w=0$ 在正长度开轴的局部型上。并有
$$
            \int_0^\infty \|w(\lambda)\|_{\mathcal V_A}^2 d\lambda
                             \lesssim D .
$$
确实 $v_1$ 的角型值积分为[伸缩式 (2)](../balance/virial.md)的 $3B+\|v_1\|^2/4$，$v_c$ 只在 $A=9/4$ 方向。

对固定实 $F$，$C Fd=0$。用径向紧支光滑测试乘 $Fd$ 配对，得到
$$
   (1-\partial_\lambda^2+2/\lambda^2)\langle Fd,w(\lambda)\rangle
       =-\lambda^{-2}\langle [A,F]d,w(\lambda)\rangle               \tag{7}
$$
于开轴分布，利用 $Ad=9d/4$。右端按型对偶读取。左侧的解核为
$$
 \begin{gathered}
    b_\pm(s)=e^{\pm s}(1\mp1/s),\qquad
    G(\lambda,s)=\tfrac12(b_++b_-)(\min(\lambda,s))
                                       b_-(\max(\lambda,s)).
 \end{gathered}
$$
它非负，Wronskian 直接给单位源。对 $0\le k<3/2$ 有
$$
             s^{-2}\int_0^\infty (1+\lambda)^k G(\lambda,s)d\lambda
                                      \in L^2(ds).                  \tag{8}
$$
小端 $b_++b_-=O(s^2)$，$b_-=O(1/s)$，故 $s<1$ 时左边至多 $C(1+|\log s|)$。大端按 $G\lesssim e^{-|\lambda-s|}$ 于 $s,\lambda\ge1$ 及小端估计得 $O(s^{k-2})$。因此 (7) 可在右端施以 $G$ 读成积分等式。严格地取任一紧支光滑径向测试 $h$，先在 (7) 用 $G h$ 乘两端截断。$Gh$ 在零端为 $O(\lambda^2)$，其一阶导数为 $O(\lambda)$，无穷端指数衰减。故去截断时左槽的二阶图误差趋零，右槽由 $\lambda^{-2}Gh$ 平方可积通过。可交换积分由 (8) 保证。

对每一 $\lambda>0$ 取 $g_\lambda(y)=(1-e^{i\lambda y})/\lambda$，实虚部分开。先乘 $\chi(y/n)$，$\chi$ 光滑紧支且原点附近为一。由 $|g_\lambda(y)|\le |y|$，这些测试的 $C_0$ 可统一取常数，$L\lesssim1+\lambda$。固定 $n$ 时可将 (7) 的解公式同时用于所有此类角测试。具体先取稠密可数的参数，利用 $F d$ 在角型图中关于参数连续及 (7) 右侧的可积支配恢复全族。此连续性由 $Ad=9d/4$、(4) 及角乘子一阶逼近得出。再在解公式左边让参数取所读的真长度 $\lambda$，由 (2)、(5)，
$$
 \left|\big\langle\nu(\chi(\cdot/n)g_\lambda)d,w(\lambda)\big\rangle\right|
   \lesssim (1+\lambda)^{3/4}
               (R\delta+\tau(R)+\sqrt\delta)^{1/4}
       \int_0^\infty G(\lambda,s)s^{-2}\|w(s)\|_{\mathcal V_A}ds .
$$
令 $n\to\infty$，左槽乘 $\sigma$ 即给 $N(\lambda)$。在 $\lambda$ 上积分用 (8) 的 $k=3/4$，再对 $s$ 用 Cauchy，得到
$$
       |\langle N,w\rangle|
            \lesssim\sqrt D (R\delta+\tau(R)+\sqrt\delta)^{1/4}.  \tag{9}
$$

## 配对的正下界

由[接触和式 (1)](../sum.md)的第二极点已消去，$\Re\langle N,v_1\rangle=B$。故
$$
  B^{-1}\Re\langle N,w\rangle
       =\mathbb E\int_0^\infty
          (1+\lambda)e^{-\lambda}(1-\cos(\lambda X))
                                           \frac{d\lambda}{\lambda^2}
       =\mathbb E[X\arctan X]\ge 2/\pi^2 .
$$
积分恒等式用 $-\partial_\lambda(e^{-\lambda}/\lambda)$ 分部积分后对 $X$ 求导或直接用 Laplace 积分。不等式用 $X\arctan X\ge X^2/(1+X^2)$、$\mathbb E|X|=2/\pi$ 和 $\mathbb E X^2=1$。代入 (9) 得
$$
              R\delta+\tau(R)+\sqrt\delta\gtrsim D^{-2} .
$$
按 (6) 选 $R=C D^9$，绝对常数 $C$ 足够大，即得 (1)。若另有三阶矩则用 $\tau(R)\le T_3/R$，选 $R=C D^2T_3$。因 $T_3\ge1$，同样给出所列第二界。
