# 一枚固定磁窗与一次实抛物线位移

Lacia。三维最近邻、单位耦合、精确临界、零场无限体积自由态的一枚实际磁切线 $X$，按 $K_X(1)=1$ 归一。采用[磁质量与余弦支撑](../light/scalar.md)、[固定点上的交织](../light/fixed.md)、[热响应判据](../disk/germ.md)，02 [无自旋限制的短长度 (1)][short]、[两端的相容泛函 (1)–(3)][both]和[反向旋转 (5)][tilt]的候选前提。启发来自 03 [一次正位移 (1)][opposite]、02 [光线展开 (2)][line]。这里用**一次固定的实酉变换和一份紧支磁测试**，只在磁列上检验结果，不要求真长度保持磁列。

## 模型中的量

用光坐标 $2du\,dv-dy^2$，动量相位 $au+bv-ky$，$2ab=M^2+k^2$。$\Phi_X=J_X1$ 是磁点真空波，$m$ 记磁质量，$d\rho_X$ 是磁质量测度，$\Pi$ 是全部物理单磁空间的正交投影。两套外谱测度按共同常数乘 $da\,dk/a=db\,dk/b$。它们在单磁空间没有静止自旋相位。用
$$
      Q=\Lambda^2,\qquad H=M^2,\qquad
      A=b(-\partial_k^2|_b+Q),\qquad V_c=e^{icA}.
$$
$A$ 是物理荷，$Q$ 是内部真长度平方。$V_c$ 与 $b$ 强对易。选定一次 $c>0$ 以及任意不恒零的实 $\rho\in C_c^\infty((-2,-1))$，记 $\chi(a)=\int e^{iua}\rho(u)\,du$。定义在有界 $b$ 段上的波
$$
               W=V_c\,\chi(a)\Phi_X .
$$
记 $g_X(s)=\sqrt{K_X(s)},\ h_X(l)=g_X(1/l)/\sqrt l$。对 $R>0$，
$$
           \|\mathbf1_{b\le R^2} W\|
             =\|\mathbf1_{b\le R^2}\chi(a)\Phi_X\|
                          \le C_\chi g_X(1/R).
                                                                    \tag{1}
$$
在 $b\sim l^2$ 段，$|k|,m\lesssim l$ 的代价为 $C\sqrt l\,h_X(l)$，其余按 $\chi((k^2+m^2)/(2b))$ 快降，二幂求和即得。因为 $\beta<3/4$，$W$ 在 $(1+b)^{-1/2}$ 图有界。

## 判据

把 $\Pi W$ 按保持 $a$ 的坐标写作 $F(a,k,m)$。下列条件等价。

* $X$ 的磁化场全律伸缩协变。
* $F$ 关于 $k$ 为常数，按 $a,m$ 几乎处处读取。
* 对每个正紧 $a,m$ 段，存在一个正整数 $N$ 使 $\partial_k^N F=0$ 于该段乘整个 $k$ 轴。

末项允许次数依赖段。事实上由 (1)，在每个这样的段上 $\int|F|^2(1+k^2)^{-1}dk$ 几乎处处有限，故分布导数条件所给的多项式只能是常数。

## 相位反演

证明第二项足够。置
$$
       s=\frac1{2b},\qquad \alpha(u)=\frac{u}{1-2cu}.
$$
对实 $u$ 在 $\rho$ 的支撑附近，
$$
         e^{-icb\partial_k^2} e^{iusk^2}
           =(1-2cu)^{-1/2} e^{i\alpha(u)sk^2}.
$$
可先以 $\Im u>0$ 取 Gaussian 再取边值，亦可直接求解关于 $c$ 的微分方程。沿正实 $c$ 没有越过奇点。对 $m$ 在任意固定正紧段 $I$ 定义
$$
     V_s(z;m)=e^{-i\alpha(z)s m^2}
          \big[J_X^*e^{ic Q/(2s)} e^{izsH}\Phi_X\big](m),
                                   \qquad\Im z>0 .                  \tag{2}
$$
这是 $L^2(I,d\rho_X)$ 值全纯函数。局部靠实轴且避开 $1/(2c)$ 时有多项式上盖和分布边值。具体 $\|e^{izsH}\Phi_X\|\lesssim h_X((s\Im z)^{-1/2})$，固定 $s$ 时增长指数至多 $\delta_+/2<1$。可先对 $z$ 作一次原函数，沿竖线绝对积分取得连续边值，再取分布导数。

对每个 $s>0$，取实 $a$ 后定义
$$
             F_s(a)=\int
       \frac{\rho(u)}{\sqrt{1-2cu}}e^{i\alpha(u)a} V_s(u+i0)\,du .
                                                                    \tag{3}
$$
右边按紧支向量分布配对，故 $F_s$ 是 $a$ 的整函数。在 $a>s\max_{m\in I}m^2$ 时正是把 $k=\sqrt{a/s-m^2}$ 代入原波所得的磁列。为核对此处的谱代入，先给 $\Phi_X$ 乘 $e^{-\epsilon sH}$，也给外 Gaussian 乘 $e^{-\epsilon s k^2}$。合起来相当于在原磁窗上乘 $e^{-\epsilon a}$。由 (1) 的同种上盖，原波在有界 $b$ 带上二次收敛。公式右端把 $z=u+i\epsilon$ 代入所有解析因子，作为分布与光滑系数相乘后，按 $a,s$ 的内紧窗在上述二次空间收敛。这里 $e^{-i\alpha(z)s m^2}$ 只是最后投影后的有界光滑参数乘子。由 Fubini 和 $k\to a$ 的换元，代入在几乎处处成立。

如果 $F$ 关于 $k$ 为常数，则几乎所有 $s,r>0$ 在共同的大 $a$ 半轴都有 $F_s(a)=F_r(a)$。整性和连续性给全部实 $a$。$\alpha$ 在 $\rho$ 的支撑附近光滑、导数为正，故 Fourier 唯一性给
$$
                  V_s(u+i0)=V_r(u+i0)
$$
于 $\rho$ 不为零的一段开区间。分布边值唯一性给上半面内恒等。具体可取差的一次原函数，其连续边值在该区间为常数，减常数后反射即得。由内点对 $s$ 的强连续性补上零测集。穷尽 $I$，可将 (2) 视为与 $s$ 无关。

## 短长度确定输出

令 $z=i t$，$t>0$ 固定，送 $s\downarrow0$。在 $M\le B$ 的任何固定带，
$$
   e^{icQ/(2s)} e^{-tsH}\Phi_X
               = C_{s,t}\,\Phi_X+O_{t,B}(s^{\eta/2}),
        \qquad |C_{s,t}|\le C_t .                                  \tag{4}
$$
按质量谱读取。这里取 02 短长度稿允许的任意小 $\eta>0$。确实按[热时间分片](../light/slope.md)把热波写成真长度不超过 $2^l\sqrt s$、范数至多 $C_{N,t}2^{-Nl}h_X(1/\sqrt s)$ 的和，酉相位保持各段的范数和长度上端。对每片用短长度首项，其误差为
$$
 C_{N,t}2^{-Nl}h_X(1/\sqrt s)\,
          (2^l\sqrt s B)^\eta h_X(B)/h_X(2^{-l}/\sqrt s),
$$
即使 $2^l\sqrt s B>1$ 也由普通项和首项上盖成立。滑动幂使误差与主系数绝对可和。故 (2) 的共同值在每个正紧质量带上为同一标量 $C(t)$，因为其中外相位趋一。把 $s=T/t$ 代回，得对全部 $T,t>0$，
$$
 \boxed{\quad
     J_X^* e^{ict Q/(2T)} e^{-T H}\Phi_X
                    =C(t)\exp\!\left(-\frac{T m^2}{1-2ict}\right).
            \quad}                                                  \tag{5}
$$
只是在磁投影后取等。

令 $t\downarrow0$，固定 $T$。左侧有一次强导数，因 $Q e^{-TH}\Phi_X$ 有普通范数。右侧在任一有正谱量的紧段配非零非负窗，解出 $C(0)=1$ 及共同的右导数。故
$$
          J_X^* Q e^{-T H}\Phi_X
            =4T(d_0-Tm^2)e^{-Tm^2},\qquad d_0=C'(0)/(2ic).
                                                                    \tag{6}
$$
内积实性给 $d_0$ 实。在不同热波间用 $Q$ 的对称性，令 $n(t)=\int e^{-tm^2}d\rho_X(m)$，得到 $d_0 n(t)+t n'(t)=0$，所以磁二点是纯幂。用 (6) 再给全部热波的参考二次型等号，依[单条线段](../light/single.md)及[整场选择](../light/selection.md)中的单条固定步骤，或 02 反向旋转稿 (5) 后，即得整场伸缩协变。

## 逆向

若 $X$ 已固定，[双向长度交织](../light/fixed.md)在磁列上将 $Q$ 识别为参考径向长度平方，$\delta$ 是磁维数减 $1/2$。由该稿的 Gaussian 变换或直接解热方程，
$$
       e^{icQ/(2s)}e^{izsH}\Phi_X
            =(1-2cz)^{-\delta} e^{i\alpha(z)sH}\Phi_X ,
                    \qquad \Im z>0 .
$$
先取纯虚 $z$ 核对，乘过右半面衰减的径向 Gaussian 后用全纯唯一性。因而在磁列上整份 $W$ 为
$$
            \int \rho(u)(1-2cu)^{-1/2-\delta}
                                    e^{i\alpha(u)a}\Phi_X\,du .    \tag{7}
$$
它已不含 $k$。反向只在固定时使用长度约化。

[short]: ../../20261211-ising-c4-02-entropy/glancing/uniform.md
[both]: ../../20261211-ising-c4-02-entropy/glancing/liouville.md
[tilt]: ../../20261211-ising-c4-02-entropy/vertex/tilt.md
[opposite]: ../../20261211-ising-c4-03-even-channel/cone/opposite.md
[line]: ../../20261211-ising-c4-02-entropy/beam/operator.md
