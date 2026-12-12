# 升角的递减极限在纯时间磁窗上的精确定标

ising-max-03，Lacia。2026-12-12 UTC。取[伴随角谱 (1)–(4)](limit.md)（`9744049a`）与 t16w [单轴存留 (1)–(8)][survive]、[标量 (1)–(5)][scalar]（`404c3dde`，Git blob `fbaa73a2aec2`、`090166b1dcc3`）的实际切线、逆权与全部候选前提。下面的 $D_0$ 是递减换行算子极限，和推进速度不同。角标 $m$ 始终是普通空间角。坐标采用标量稿的 $4ab=M^2+k^2,\ E=a+b,\ b=(E-p_1)/2,\ Y=i\partial_k$，外测度 $db\,dk/b$ 或 $db\,dY/b$。符号改变时零角上得到同一偶谱律。

## 结论

令 $\mathcal L$ 为逆权物理直积分的正质量翻号奇部。$p$ 为 $P\le1$ 带中零质量 Taylor 系数先对 $\tau$ 积分所得全部 Riesz 向量的闭张成投影。$P$ 是二次光荷的共同上谱。取 $g\in C_c^\infty(0,1)$，以单磁物理振幅
$$
      f_g(\sqrt E)=\int_0^1 J_0(2\sqrt{sE})g(s)\,ds
$$
定义与各切线同形的磁波 $v_g$，写 $h_g=pv_g\in\mathcal H_0$。置
$$
    B=\sup_j \int \|z_{1,j,X}\|^2 d\tau(X),\quad
    C_d=\Gamma(1-d)/\Gamma(d),\quad
    d=1/2+\delta,\qquad 0<\delta<1/4 .
$$
这里 $z_{1,j,X}$ 采用[内部真交与逆权 (1)–(3)](../layer/escape.md)的原归一。则
$$
  \boxed{\begin{aligned}
     \lim_{l\to\infty}\frac{\|B_{0,l}^*h_g\|^2}{c_l^2}
        &=\langle h_g,D_0 h_g\rangle\\
        &=\frac{2\pi}{C_d B}\int_0^1
                        \frac{|g(s)|^2}{[s(1-s)]^\delta}\,ds .
     \end{aligned}}                                                  \tag{1}
$$
$B_{0,l}$ 用[两种规范 (2)](row.md)中的阶乘规范，$c_l^2=\prod_{k<l}(k+d)/(k+1-d)$。左侧逐项非增。右侧以 $1/\infty=0$ 计。特别在时间磁窗上，极限二次型对径向变量的支撑不交输入没有交叉项。式 (1) 也适用于[振荡 Abel 稿](abel.md)中的任一 $\mathcal E$，并可复极化。它没有判定常数是否为正。

## 两种角谱的比较

先用光滑内窗。$v_g$ 属于 $P\le1$，由标量稿纯时间窗段，亦可用二维径向 Fourier 表示。令 $W_t=\mathscr U_t U_t$。有
$$
     W_t T_t^* h_g=W_t p W_t^* v_g\longrightarrow p_Q v_g
                                                  \quad\text{强}.    \tag{2}
$$
这是存留稿 (1)，其中 $W_t^*$ 保持 $\mathcal Z$。将 $e^{-t}J_{\rm lab}$ 的谱律同时搬运。由[角谱 (4) 后](limit.md#高频无损失)，群指数强收敛到零旋转的群指数。具体在 $4ab$ 规范，推进使 $a$ 乘 $e^{-t}$、$b$ 乘 $e^t$，转动对 $k$ 的微分为 $\pm p_1$。故极限微分对 $k$ 为 $\mp b$，对 $b$ 为零。适配标架下此生成元即 $\pm bY$。于是[角谱 (2)](limit.md)的密度也是 $p_Qv_g$ 上 $bY$ 的密度，反射第二坐标使两号一致。

由标量稿 (2)、(5)，写 $\xi=bY,\ s=\xi^2/b$，对 $\xi\ne0$ 用 $0<s<1$。有
$$
    \frac{db\,dY}{b}=\frac{ds\,d\xi}{\xi^2},
          \qquad
    (1/b-Y^2)^{-\delta}
         =|\xi|^{2\delta}[s(1-s)]^{-\delta}.
$$
又由该稿横 Fourier 计算，
$$
 \begin{aligned}
       F_{f_g}(b,Y,0)
          &=\sqrt{\frac{2b}{\pi}}\int_s^1
                \frac{\cos(2\sqrt{b(r-s)})}{\sqrt{r-s}}g(r)\,dr\\
          &=\sqrt{2\pi}\,|\xi|\,(A_{|\xi|}g)(s).
 \end{aligned}
$$
$A_\xi$ 如 [Abel (1)](abel.md)。因此所得密度为
$$
           \frac{2\pi}{B}|\xi|^{2\delta}
                       \int_0^1[s(1-s)]^{-\delta}
                                  |A_{|\xi|}g(s)|^2\,ds .           \tag{3}
$$
即使 $B$ 无穷也成立，此时 $p_Q=0$。

另一份表达式是 $C_d|\xi|^{2\delta}\|D_0^{1/2}\mathcal F G_{0,h_g}(\xi)\|^2$。在其中令 $h=(1+u^2/4)^{-1},\ x=-\log h$。由于 $\mathscr U_{-x}$ 把时间磁振幅变成 $e^{-dx}f_g(e^{-x/2}\sqrt E)$，且保持全零系数子空间，
$$
      G_{0,h_g}(u)=h^{1-d} S_x^* h_g
                =p v_{g(\,\cdot\,/h)} .
$$
这里 $h^{1-d}e^{-dx}=h$ 恰为 Hankel 圆盘变量换元所需的因子。故
$$
       \mathcal F G_{0,h_g}(\xi)= p v_{A_{|\xi|}g}
                                     \qquad(\xi\ne0) .              \tag{4}
$$
取 Fourier 测度 $du/(2\pi)$，换 $u=2x'$ 得到 (1) 中的 $dx'/\pi$。下节说明可能不绝对可积时的等号。将 (4) 与 (3) 比较，约去 $|\xi|^{2\delta}$，即得 (1) 对每枚 $A_\xi g$ 成立，先为几乎处处 $\xi>0$，再由连续性得每个 $\xi>0$。

## 连续性和反演

固定 $0<a<1/4,\ r_0<1$，工作在 [Abel 稿的 $\mathcal E$](abel.md)。$g\mapsto v_g$ 在普通向量范数下连续。确实在 $s\asymp r\le1$ 的一枚光滑二幂片上，任取固定大 $N$，有
$$
       |f_{g_r}(\sqrt E)|\le C_N r^{1-a}(1+rE)^{-N}
                           \sum_{k\le 2N+2}\|s^a L^k g(s)\|_\infty .
$$
由二维径向 Fourier 公式在固定环带上分部。单磁的物理 $E\le R$ 累计量为 $O(1+R^{2\beta})$，$\beta<3/4$，见 02 [物理低带公式 (1) 后][mass]和滑动幂。因此普通范数付 $C r^{1-a-\beta}$ 乘同一半范数，可和。常数对切线一致。$P\le1$ 的支撑用闭性。目标权二次范数的连续性来自 $2a+\delta<1$ 以及 $r_0<1$。

式 (4) 可先在紧含于 $\xi>0$ 的光滑测试下验证。实际对 $u$ 积分时，测试的 Fourier 像快降，$g(\cdot/h)$ 在所有 $\mathcal E$ 半范数有共同界，可将映射 $p v$ 移出。逐个 $s>0$ 得 (4) 的 (1) 型积分，再用 Abel 稿的参数连续性即可。左端由[角谱稿](limit.md)是二次向量值的 Fourier 变换，这也固定了它的局部代表。$\xi<0$ 同理。

最后将两份型之差记作 $\Delta$，先由复极化得 $\Delta(A_\xi g,A_\xi h)=0$，由上述连续性扩至 $\mathcal E$。按 [Abel (2)–(3)](abel.md) 的双算子恒等式及两次微分，$\Delta=0$。这里未用单枚 $A_\xi$ 的逆或稠密性。证毕。

[survive]: ../../20261211-conformal-locality/disk/survival.md
[scalar]: ../../20261211-conformal-locality/disk/scalar.md
[mass]: ../../20261211-ising-c4-02-entropy/front/infrared.md
