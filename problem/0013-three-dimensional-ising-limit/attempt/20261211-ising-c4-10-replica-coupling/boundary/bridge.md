# 同高度真面标记的两个频率变化

ising-10（t17r）内部稿。采用[单热窗](heat.md)的同一实际切线和规范。用 05 的[单点角频率 (1)–(5)](../../20261211-ising-c4-05/boost/spin.md)、[平方标定 (1)–(2)](../../20261211-ising-c4-05/energy/square.md)和 02 的[内部位置二阶矩](../../20261211-ising-c4-02-entropy/review/orbit.md)及其候选输入。这里从角频率到物理测试只需要**有界特征函数**的弱极限。没有撤除对角动量二阶矩的大值截断。

## 只在同一真平面计算

在高度零的真面给出全部记录 $\xi$。$v_0(X(x,y,r))$ 是正高度磁点在面上原点的单点能量向量，其两点内积核记为
$$
       e_r(z,z')=e_0(X(z,r),X(z',r)),\qquad z=(x,y)\in\mathbb R^2.
$$
按 05 平方标定，它由同一面上的两份条件协方差之积给出。准确地说，设 $A_h^0$ 是该稿的近面正磁窗，$d(h)$ 为该稿的正系数，则
$$
    e_r(z,z')=\lim_{h\downarrow0}d(h)E\!\left[
       \Gamma_\xi(A_h^0,X(z,r))\Gamma_\xi(A_h^0,X(z',r))\right].
$$
磁点先用分离壳。按条件 FKG，$e_r$ 逐点非负，且为正半定核。它也是 t16x [真面标记桥 (2)](../../20261211-ising-kac-fold/path/bridge.md)以两枚磁窗为端点、时长 $2r$、在中间时刻读取位置的未归一密度。确实按[同一位置的能量](../../20261211-ising-c4-05/energy/measure.md)，桥的两份梯度相乘再按 $\pi M$ 积分就是该密度乘位置面积。先对两个端点及位置取紧支窗，再按平移和核的连续性读到给定点。以下也可仅用 $e_r$ 的条件协方差版本。

给 $r>0$ 和面动量 $p=(p_1,p_2)$，定义
$$
          U_r(p)=\frac{e^{r|p|}}{2\pi}
                      \int e^{-ip_1 x+ip_2 y} v_0(X(x,y,r))\,dx\,dy .
$$
在任意固定 $r,p$，向量积分绝对收敛，见 05 角频率稿 (4)。任意两份内积都能直接用实核 $e_r$ 计算。令 $\alpha$ 为 $(0,\infty)$ 上一枚固定光滑紧支概率密度，记 $[a(r)]_R=\int\alpha(s)a(Rs)\,ds$。取 $0<q<1$ 和
$$
 \begin{aligned}
      p_0&=(r,0),\qquad p_1=(r/(1-q^2),0),\\
      p_\pm&=r(\cos(q/(2r)),\ \pm\sin(q/(2r))),\\
      N_X(r,q)&=\|U_r(p_1)\|^2-\|U_r(p_0)\|^2,\qquad
      C_X(r,q)=\|U_r(p_+)-U_r(p_-)\|^2 .
 \end{aligned}
$$
$N$ 只改模，$C$ 只改方向。每个 $r$ 的四份读数取相同高度 $r$。对 $C$ 令 $(n,k)=p_+$，则
$$
   C_X(r,q)=\frac{e^{2r^2}}{\pi^2}
           \iint\cos(n(x-x'))\sin(ky)\sin(ky')e_r(z,z')\,d^2z\,d^2z' .
                                                                    \tag{1}
$$
尽管 $C$ 非负，被积函数的符号会变化。因此 $e_r$ 的逐点上盖即便常数很小，也未必支付外面的指数。

## 极限和必要反测

令 $f=f_{1/2}$，$\mu_f(dz)=\langle Jf,\mu(dz)Jf\rangle$ 为 05 角频率稿的内部位置有限正测度。则
$$
 \boxed{\begin{aligned}
      \lim_{R\to\infty}[N_X(r,q)]_R &=h_X(1-q^2)-h_X(1),\\
      \lim_{R\to\infty}[C_X(r,q)]_R &=2\int(1-\cos(qz))\mu_f(dz),\\
      \lim_{q\downarrow0}\lim_{R\to\infty}
           \frac{[N_X(r,q)-C_X(r,q)]_R}{q^2}
          &=D(X).
 \end{aligned}}                                                     \tag{2}
$$
因此若每一实际切线均有某一列 $q\downarrow0$ 使
$$
             \lim_{R\to\infty}[N_X(r,q)-C_X(r,q)]_R
                                                \le o_X(q^2),       \tag{3}
$$
则有完整 C。条件 (3) 未取得。若 C 失败，在 02 选出的回归测度上必有**正测度的一组** $X$ 和共同 $c>0$，使对每个 $0<q<1$ 都有
$$
            \lim_{R\to\infty}[N_X(r,q)-C_X(r,q)]_R\ \ge c q^2 .      \tag{4}
$$
任意一条[有限迹积分](balance.md#结论)的非固定等维返回或反向连接轨道上，以对数时间 Lebesgue 测度代替回归测度也有同一结论。此处 $c$ 可依测度选取。没有声称只出现 (4) 就能排除固定点以外的轨道。

## 证明

记 05 的等距标架为 $\mathcal W(p)$，区别于参考截断的 $W_a^\delta$。对任一 $\tau>0$，$p=(r/\tau,0)$ 时
$$
 \begin{aligned}
      U_r(p)&=\mathcal W(p)
              \exp[-r(\sqrt{(r/\tau)^2+M^2}-r/\tau)],\\
      \exp[-r(\sqrt{(r/\tau)^2+M^2}-r/\tau)]
                             &\longrightarrow e^{-\tau M^2/2}
                              \quad\text{于 }L^2(\rho_X).
 \end{aligned}                                                       \tag{5}
$$
标架公式先对有理正高度同时取满测集，再用正高度的连续性。按 05 的旋转协变，在几乎每个半径同时允许任意角度。连续性可直接用正高度紧段上单点位置核的尾和点外导数。指数差写成 $\tau M^2/(\sqrt{1+(\tau M/r)^2}+1)$，$r\ge1$ 时有 $c_\tau\min(M^2,M)$ 下盖，故质量多项式上盖足够。对 $\tau=1-q^2,1$ 即得首式。也有 $N_X(r,q)\ge0$，因固定 $r$ 时指数差关于 $|p|$ 递减。

对 $p_\pm$ 取 $\tau=1$，按 (5) 和等距可将输入同时换成 $f$，代价在 $[\,\cdot\,]_R$ 下为 $o(1)$。相对转角等于 $q/r$，两向量差的模平方按角投影分解为
$$
            2\sum_{j\in\mathbb Z}(1-\cos(qj/r))
                            \|\Pi_j\mathcal W(r,0)f\|^2 .
$$
对这个有界乘子用 05 的角频率弱极限 (1)，得 (2) 第二行。最后在极限测度中才用 $2(1-\cos(qz))\le q^2 z^2$ 及 $\int z^2\mu_f(dz)=\|\Lambda J f\|^2<\infty$。第一行在 $q=0$ 处的二次系数为 $-h_X'(1)$，得第三行。核的可测性可先以固定距离两面磁窗在可数柱代数上求条件投影，再按平方标定、壳或窗收缩、空间截断所得的极限理解，故 $D$ 是 Borel 读数。

在[回归稿 (1)](balance.md)的两种情形中，回归测度下 $I$ 的正扩展平均严格正，故 $D>0$ 的集合有正测度。单条等维或反向轨道的 $I$ 有严格正的反常积分，也给同一结论。取某个 $c>0$ 使 $\{D\ge c\}$ 仍有正测度。由 $h_X$ 凸及余弦上盖，
$$
        \lim_{R\to\infty}[N_X(r,q)-C_X(r,q)]_R\ge q^2 D(X)
                         \qquad(0<q<1) ,
$$
即得 (4)。这也说明在 (3) 中允许逐条切线选趋零序列。

## 保持共同高度的平滑

再用[对数 Gaussian (1)](gaussian.md)。任取 $\varepsilon>0$。可以用同一份 $e_r$ 读出该稿**普通绝对可积**的 $I_\varepsilon$。具体地，对 $s\in\mathbb R$ 设 $\lambda=e^s$、$\tau=\lambda^2$，仅将前三行的频率替成
$$
     p_0=(r/\tau,0),\qquad
     p_1=(r/[\tau(1-q^2)],0),\qquad
     p_\pm=\frac r\tau(\cos(q\lambda/(2r)),\ \pm\sin(q\lambda/(2r))) .
$$
相应两份模平方差记为 $N_{X,s},C_{X,s}$，其中 $C$ 始终是先作向量差再取模平方。则
$$
 \boxed{\quad
       I_\varepsilon(X)=\lim_{q\downarrow0}\lim_{R\to\infty}
             \left[\int_{\mathbb R}\psi_\varepsilon(s)
             \frac{\pi [N_{X,s}(r,q)-C_{X,s}(r,q)]}
                  {q^2 h_X(\tau) A(\sigma_sX)}\,ds\right]_R .
       \quad}                                                       \tag{6}
$$
分母只用普通二点。$[\,\cdot\,]_R$ 的积分变量现取 $r=Ru$，密度 $\alpha(u)$。

确实只对 $X$ 自身应用 (5)，以 $r/\tau$ 为角频率稿的半径。两方向的角差为 $(q/\lambda)/(r/\tau)$。于是先令 $R\to\infty$，两项分别趋向
$$
   h_X(\tau(1-q^2))-h_X(\tau),
       \qquad
   2\int(1-\cos(q z/\lambda))\mu_{f_{\tau/2}}(dz).
$$
按 [05 长度换元 (3)](../../20261211-ising-c4-05/energy/resolvent.md#换元与高质量尾)，两项之差除以 $q^2 h_X(\tau)$ 在 $q\downarrow0$ 时给 $D(\sigma_s X)/h_{\sigma_s X}(1)$。对固定 $q$ 及 $r\ge1$，(5) 中的指数差至少为 $c\min(\tau M^2,r M)$，替换成 $\tau(1-q^2)$ 时常数可依赖 $q$。因此模平方除以 $h_X(\tau)$ 至多 $C_q(1+h_X(\tau)^{-1})$，这里使用固定倍率热时下质量积分可比。由 $h_X(\tau)=\lambda K_X(\lambda) h_{\sigma_sX}(1)$，此上盖至多随 $|s|$ 指数增长。$R$ 极限后，$q\le1/2$ 时以余弦二阶上盖和 $h_X$ 的导数估计，两项各自除以 $q^2 h_X(\tau)$ 一致有界。两次都能在 $s$ 上用支配收敛，得 (6)。没有把无穷测度 $m$ 的积分移入 $q$ 或 $R$ 的极限内。

结合[平滑稿 (1)](gaussian.md#结果)，(6) 最终读数在回归测度上有普通严格正积分，任意一条等维返回或反序的有限迹积分非固定轨道也如此。这里的 $\varepsilon$ 可任意预先选定，仍无足够的反向不等式。
