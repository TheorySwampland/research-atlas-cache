# 四角损失等于两份模轨道误差

Lacia。补齐 02 [余循环 (1)][cocycle] 舍去的非负项。先只需忠实有限矩阵，后一节用于[两张图 (1)](graph.md)的无限代数。与 12 [模条带][recovery] 中标量恢复态的比较不同，这里两份误差都按向量的**平方**累加。时间为 $\Delta^{it}$ 的参数，熵为自然对数。

## 同一条带的两边

在 $X,B,Y$ 三个矩阵因子的张量积上取忠实态 $\rho$。写
$$
     a=\rho_{XB},\qquad b=\rho_B,\qquad d=\rho_{BY},\qquad
     U(t)=a^{it}\rho^{-it},\qquad V(t)=b^{it}d^{-it}.
$$
缺的张量腿按恒等补齐。记 $\|\cdot\|_2$ 为未归一迹的 Hilbert–Schmidt 范数。设
$$
  \begin{aligned}
    R(t)&=(U(t)-V(t))\rho^{1/2},\\
    T(t)&=\rho^{1/2+it}a^{-it}
                  -d^{1/2+it}b^{-1/2-it}a^{1/2}.
  \end{aligned}
$$
则
$$
 \boxed{\quad I(X:Y\mid B)
       =\frac{\pi}{2}\int_\mathbb R
           \left(\frac{\|R(t)\|_2^2}{\sinh^2(\pi t)}
                 +\frac{\|T(t)\|_2^2}{\cosh^2(\pi t)}\right)dt .
        \quad}                                                      \tag{1}
$$
特别 $T(0)$ 是真实平方根和按 $BY,B,XB$ 先后拼接的振幅之差。矩阵次序不能更换。

**证明。** 取
$$
             f(z)=\operatorname{tr}(\rho^{1-z} d^z b^{-z} a^z),
                           \qquad 0\le\Re z\le1/2 .
$$
有 $f(0)=1,\ f'(0)=-I(X:Y\mid B)$。实部零的边上，$f(it)=\operatorname{tr}(\rho V(t)^* U(t))$。另一边上，$f(1/2+it)$ 正是 $T(t)$ 两个被减向量的内积，取内积右槽线性。第二个向量范数平方为
$$
        \operatorname{tr}\big(d\,b^{-1/2-it}a b^{-1/2+it}\big)
            =1,
$$
先迹掉 $X$ 即可。各对均为单位向量，所以两边 $1-\Re f$ 恰为对应差平方的一半，$|f|\le1$ 在全带成立。对 $x\in(0,1/2)$ 沿两边取 Poisson 核，依次为
$$
          \frac{\sin(2\pi x)}{\cosh(2\pi t)\mp\cos(2\pi x)}.
$$
由 $1-\Re f(x)$ 除 $x$ 后令 $x\downarrow0$，第一边用 $\|R(t)\|_2=O_\rho(|t|)$，其余用指数尾。所得为 (1)。这里求导在每个固定有限表上做，式 (1) 本身没有最小本征值费用。

## 一般相对图

设 $\mathcal H,\mathcal K$ 为两个 Hilbert 空间。$S_1\subset S_2$ 为从 $\mathcal H$ 到 $\mathcal K$ 的闭稠定反线性算子，写 $S_i=J_i\Delta_i^{1/2}$，设 $J_i$ 反酉，$\Delta_i$ 无核。令 $\xi$ 为两份 $\log\Delta_i$ 的绝对一阶矩有限的向量。则
$$
 \boxed{\quad
 \begin{aligned}
  \langle\xi,(\log\Delta_1-\log\Delta_2)\xi\rangle
   =\frac{\pi}{2}\int_\mathbb R \bigg(
       &\frac{\|(\Delta_2^{it}-\Delta_1^{it})\xi\|^2}{\sinh^2(\pi t)}\\
       &+\frac{\|(J_2\Delta_2^{it}-J_1\Delta_1^{it})\xi\|^2}
                     {\cosh^2(\pi t)}\bigg)\,dt .
 \end{aligned}\quad}                                                  \tag{2}
$$
左边是两个谱积分之差。把[两张图 (1)](graph.md)的 $S_i$ 和 $\xi=\Omega$ 代入，就是原代数 $A,M_1,M_2$ 的相对熵增量，无需选择独立的有限测量精度。此时 $J_i$ 从原表示指向两份空间的乘积表示。

**证明。** 记 $P_i(s)$ 为 $(h,e^{-s/2}\overline{S_i h})$ 的图投影。沿用图稿的对数积分，有
$$
   \langle\xi,(\log\Delta_1-\log\Delta_2)\xi\rangle
      =\int\|(P_2(s)-P_1(s))(\xi,0)\|^2 ds .
$$
置 $x_i=\log\Delta_i$，用 $J_i^\flat$ 表取值于 $\overline{\mathcal K}$ 的线性化，令
$$
     g(u)=\frac1{1+e^{-u}},\qquad
     k(u)=\frac1{2\cosh(u/2)}.
$$
则两投影各自的向量为
$$
              (g(s-x_i)\xi,\ J_i^\flat k(s-x_i)\xi).
$$
变换核用 $e^{its}$。$k$ 的变换为 $\pi/\cosh(\pi t)$，$g'$ 的变换为 $\pi t/\sinh(\pi t)$，两者均由换元 $e^s$ 的 Beta 积分。第一槽单项可以先作分布导数，差向量已在 $L^2(ds)$，于 $t\ne0$ 复原后不可能再多出零频原子。第二槽可直接取 Fourier 变换。于是两个槽用 Plancherel 后各给 (2) 中的一项。若取普通真空 Tomita 算子，则 $J_i$ 为通常模共轭，公式对任一这样的测试向量都成立，未限制为实向量。

## 使用界线

(1) 在每个矩阵表上的直接充分条件是两份差在 $|t|\le T$ 上分别有上盖 $C\min(|t|,1)r(t)$ 和 $C r(t)$。各自超过 $T\ge1$ 的积分只付 $O(e^{-2\pi T})$。因此
$$
        I(X:Y\mid B)\le C'\left(e^{-2\pi T}
                 +\int_{-T}^T e^{-2\pi|t|}r(t)^2\,dt\right).          \tag{3}
$$
(2) 的单位输入有同样上盖。特别若目标为 $o(e^{-s})$ 的单胞损失，$2\pi T>(1+\epsilon)s$ 和 $r(t)\le C e^{-\alpha s+\pi |t|}$、$\alpha>1/2$ 就够。因实际磁幂下界严格大于半，这个门槛与单次磁振幅的平方相容。这里只给所需的**两槽相对模轨道**规格，未把 02 [滞留 (1)][stay] 的单个真空交换子当作相对模向量的上盖。

[cocycle]: ../../20261211-ising-c4-02-entropy/cocycle.md
[recovery]: ../../20261212-ising-12-scale-flow/cone/recovery.md
[stay]: ../../20261211-ising-c4-02-entropy/vertex/stay.md
