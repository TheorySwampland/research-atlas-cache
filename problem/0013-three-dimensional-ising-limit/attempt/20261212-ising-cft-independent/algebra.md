# 改变温度不改变同一时间零菱形内的局部代数

采用[实时间有限传播 (1)](causal.md)与[逆温度逼近 (1)](inverse.md)及全部候选输入。这里始终在**原临界磁表示**内工作。对任一实 $b\in L^\infty_{\rm loc}(\mathbb R^2)$，定义
$$
      \mathcal R_b(r)=
          \big\{ \alpha^b_s(B(f)):
             f\in C_c^\infty(\mathbb R^2;\mathbb R),\
                        |s|+\max_{\operatorname{supp} f}|x|<r
                 \big\}'' ,
       \qquad B(f)=e^{iX_0(f)} .
$$
由 t13v [磁场生成式 (5)](../20261211-ising-kac-fold/modular/energy.md)，$\mathcal R_0(r)=\mathcal B_r$。结论是
$$
          \boxed{\qquad \mathcal R_b(r)=\mathcal B_r .\qquad}
 \tag{1}
$$
中心可任意作空间平移。这是**有共同时间零截面**的菱形，演化 $\alpha^b$ 本身随 $b$ 改变。左边没有预先加入临界动力学或任意重采样投影作为生成元。

正向包含由[有限传播](causal.md)及支撑的严格余量。先证紧支有界 $b$ 的反向。取 $\operatorname{supp} f\subset B_u$、$u+|t|<r$。在[逆逼近](inverse.md)用 $c=-b$，得到
$$
            \alpha^0_t(B(f))=
             {\rm s}\!-\!\lim_{\rho\downarrow0}
            e^{it(H_b-V_\rho(c))}B(f)e^{-it(H_b-V_\rho(c))}.
 \tag{2}
$$
如果在右边直接把全空间势拿来作级数，就不能保持菱形中的支撑。重复[移动边带 (2)–(4)](causal.md#随时间扩张的内区)，这次把未扰动传播改为 $\alpha^b$。它由[因果式 (1)](causal.md)将 $\mathcal B_{a+}$ 送入 $\mathcal B_{a+|s|+}$，所以移动内区的传播结论依旧对右极限代数成立。与外侧乘法的对易只用正距离，边圈的等号位置在面积积分中可忽略。内区、边带的积分和及余项估计不变。

设 $t\ge0$，移动半径为 $u+s+4j\rho$。对 $\delta<r-u-t$、$k=\lfloor\delta/(8\rho)\rfloor$，右侧截到第 $k$ 步之前的各项皆属于 $\mathcal R_b(r)$。事实上对其中每段内传播再按其有界内势作完整 Duhamel 展开。每一项是以 $\alpha_t^b(B(f))$ 及下列类型的算子作反复对易得到的。
$$
             \alpha^b_{t-s}\left(
                    \int_{D(s)} c(x) W_\rho(0,x)\,d^2x\right),
 \quad     D(s)\subset B_{u+s+4j\rho+\rho},\qquad j<k .
$$
这是由传播的群律将所有自由段移到最内层得到。$W_\rho$ 为时间零磁乘法，支撑多出 $\rho$，可由该小片的指数磁窗作有界 Borel 演算。故每份的总半径至多 $u+t+4j\rho+2\rho<r$。有限 $\rho$ 时各段有界扰动级数及强积分保留代数成员资格。余项以范数趋零，由 $d<2$ 的同一阶乘上盖。结合 (2) 得反向包含。负时间照换时间方向。

对局部有界 $b$ 选任一与它在 $B_{r+1}$ 相同的紧支截断。按[空间截断无关性](causal.md)，定义 $\mathcal R_b(r)$ 所用的全部生成元都不变。因此 (1) 对任意剖面成立。本页不需要瞬时能量密度是同一型域上的微扰，故也适用于[型域分离](alternate.md)一支。
