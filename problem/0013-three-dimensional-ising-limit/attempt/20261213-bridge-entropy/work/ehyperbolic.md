# 反射差的正性把体磁化、位移和 Casimir 幅联在一起

## 1　任意切线上的镜像差

采用[矩阵场序](matrixghs.md)、[正壁恢复](dfield.md)、[磁近对余幂](dmixed.md)及其候选输入。$R$ 表关于平壁反射。对上半空间体磁槽 $z,w$，以下为纸面候选，
$$
    \boxed{\quad
       \mathcal R(z,w)=G(z-w)-G(z-Rw)-C_+(z,w)\succeq0 .
                 \quad}                                            \tag{1}
$$
对角连续值为 $m(t)^2-G(2t e_3)$。这里 $C_+$ 是正壁协方差。证明只需在题定真空原格上取翻过壁后反号的**线性**读数，将整面钉正。方差由矩阵场序只能减小。未钉时为真空减镜像的二倍，已钉时由最近邻分隔为正壁协方差的二倍。先有限反射对称盒再自由耗尽，或先取紧片再扩成整面。点重合时真空方差与正壁方差中的裸平方精确消去。按磁单位传入切线即得。对角连续也可由[正核分解](epositive.md)第 1 节的同一近对估计。这一证明不要求极限里有逐样本的边界条件。

## 2　固定端上转为实的一维正谱

下文额外采用[正壁固定端 (1)–(3)](dboundary.md)的候选条件。设 $Q$ 是题定实际固定端，$G(z)=|z|^{-2d}$，$1/2<d<1$。本页 $C_D$ 是该端的单壁位移幅，$m_Q=m(1)$。写
$$
   z=(x,t),\quad w=(y,u),\quad
   \cosh h=\frac{|x-y|^2+t^2+u^2}{2tu},\qquad q=e^{-h}.
$$
由半空间共形协变，$f(h)=(tu)^d C_+(z,w)$ 只依赖双曲距离 $h$，因保持半空间的 Möbius 群在等双曲距离的有序点对上传递。将 (1) 两端分别乘 $t^d,u^d$，得连续正定核
$$
 \begin{split}
   R_d(h)&=L_d(h)-f(h),\qquad R_d(0)=m_Q^2-4^{-d},\\
   L_d(h)&=(2\sinh(h/2))^{-2d}-(2\cosh(h/2))^{-2d}\\
         &= 2\sum_{n\ge1,\ n\ \mathrm{奇}} b_n e^{-(n+d)h},
                          \qquad b_n=(2d)_n/n! .
 \end{split}                                                       \tag{2}
$$
直接从[半球 Hilbert 空间末节](dboundary.md)，取竖直轴两内点高度 $a,b<1$，将各自中心化磁点乘 $a^d,b^d$，则镜内积为 $f(-\log(ab))$。伸缩半群谱展开给
$$
       f(h)=\sum_{\lambda\ge3} A_\lambda e^{-\lambda h},\qquad
       A_\lambda\ge0,\qquad
       A_3=\frac{c_m^2}{C_D},\qquad c_m=\frac{2d m_Q}{\pi}.          \tag{3}
$$
确实每个能级上的投影分别为 $a^\lambda,b^\lambda$ 乘固定向量，在任意较小半球内先取点后放大即可。能量三由同稿 (3) 的位移系数给出。

先取二乘二主子式 $R_d(0)\ge R_d(h)$。任意 $0<q<q_0<1$，
$$
     f(-\log q)\le(q/q_0)^3 f(-\log q_0)
                 \le(q/q_0)^3 q_0^d(1-q_0)^{-2d} .
$$
第二步对两个磁点用逐项 GHS 撤场。因 $L_d\ge 4d q^{1+d}$，得到显式严格改进
$$
 \boxed{\begin{split}
     m_Q^2&\ge 4^{-d}+\Delta_d,\\
     \Delta_d&=\sup_{0<q<q_0}
        [4d q^{1+d}- q^3 q_0^{d-3}(1-q_0)^{-2d}]>0,\qquad
                q_0=\frac{3-d}{3+d}.
 \end{split}}                                                       \tag{4}
$$
$q_0$ 使负项的系数最小。标量下界之外，沿两水平坐标取零动量还保留全部高度比。对任意有限组高度，取相同大方片常数测试、除以方片面积并取极限，矩阵序给
$$
      \int_{\mathbb R^2} R_d(h)\,d^2(x-y)
          =2\pi tu\int_{|\log(t/u)|}^\infty R_d(h)\sinh h\,dh
              \quad\text{在两高度槽上半正定}.
$$
水平尾可积，因 $L_d=O(e^{-(1+d)h})$ 而 $f=O(e^{-3h})$。消去正对角因子 $t,u$，所得是对数高度差的连续可积正定函数。取它的普通 Fourier 变换，得每个实 $\omega$ 都有
$$
            \int_0^\infty R_d(h)\sinh h\,
                          \frac{\sin(\omega h)}{\omega}\,dh\ge0 .   \tag{5}
$$
零频取极限 $h$。这一步没有使用双曲空间调和分析的分类定理。

## 3　位移后代态的整串贡献

只取 (3) 第一项会损失一整串确定为正的贡献。以下直接在同一半球空间投影，不假设边界共形块展开。令 $V_r$ 为半径 $r<1$ 的壁圆上 $D$ 的等角度平均所制备的向量，$U_a$ 为上文乘 $a^d$ 的中心化磁点向量。制备 $D$ 用[低点替换](dfield.md)作反射范数极限，内圆和外像正距，交叉项只用分离矩。因此这些向量存在，角平均按连续内积作。由[边界二点 (2)](dboundary.md)，
$$
 \begin{split}
  (V_r,V_l)&= C_D\int_0^{2\pi}
            (1-2rl\cos\theta+r^2l^2)^{-3}\frac{d\theta}{2\pi}
        = C_D\sum_{n\ge0} c_n^2(rl)^{2n},\\
  (U_a,V_r)&=c_m a^3(1+a^2 r^2)^{-3}
       =c_m\sum_{n\ge0}(-1)^n c_n a^{3+2n}r^{2n},
                \qquad c_n=(3)_n/n! .
 \end{split}                                                       \tag{6}
$$
第一行只需分解成两份共轭二项式级数。故 $V_r$ 的闭张成等距于序列空间中向量 $(\sqrt{C_D}c_n r^{2n})_n$ 的闭张成，后者为全空间，因幂级数系数唯一。$U_a$ 的正交投影坐标为 $(c_m(-1)^n a^{3+2n}/\sqrt{C_D})_n$。这个闭子空间在伸缩半群下不变，因 $V_r\mapsto e^{-3l}V_{r e^{-l}}$，其正交补也不变。因此
$$
      f(h)=\frac{c_m^2}{C_D}\frac{e^{-3h}}{1-e^{-2h}}
                        +\sum_{\lambda\ge3} a_\lambda e^{-\lambda h},
                     \qquad a_\lambda\ge0 .                        \tag{7}
$$
余项不可能为零。$h\downarrow0$ 时由 (2) 和有界的 $R_d$，$f(h)\sim h^{-2d}$，第一项仅为一阶极点，$2d>1$。

## 4　对每个频率的限制

设
$$
 \begin{split}
   P_\lambda(\omega)&=
          \frac1{(\lambda-1)^2+\omega^2}
                  -\frac1{(\lambda+1)^2+\omega^2}>0,\\
   U_d(\omega)&=2(4+\omega^2)
                \sum_{n\ge1,\ n\ \mathrm{奇}} b_n P_{d+n}(\omega),
                   \qquad \mathcal U_d=\inf_{\omega\in\mathbb R} U_d(\omega).
 \end{split}
$$
对纯指数 $e^{-\lambda h}$，(5) 中的变换为 $P_\lambda/2$，对 $e^{-3h}/(1-e^{-2h})$ 为 $1/(2(4+\omega^2))$。逐项可用 $h\sinh h$ 乘各自正级数支配，在零处只需 $d<3/2$，在远处用 (2) 和 (3)。故
$$
          \frac{c_m^2}{C_D}
            +(4+\omega^2)\sum_{\lambda\ge3}a_\lambda P_\lambda(\omega)
                           \le U_d(\omega).                        \tag{8}
$$
右侧在有限段连续严格正，$|\omega|\to\infty$ 时仅取 $n\asymp|\omega|$ 就给 $c_d|\omega|^{2d-1}$ 的下盖。故下确界在有限频率处取得。由余项非零，结合 (4) 和[压力下界 (2)](elmoment.md)得到
$$
 \boxed{\qquad
    \mathcal I_Q(1)>\frac{\pi}{48} C_D
       > \frac{d^2 m_Q^2}{12\pi\,\mathcal U_d}
       \ \ge\ \frac{d^2(4^{-d}+\Delta_d)}{12\pi\,\mathcal U_d}.
                 \qquad}                                          \tag{9}
$$
只需 $d$ 就有显式的无量纲正下盖。各幅均用同一硬正壁及同一台阶定标。对一般实际切线仍有 (1)，但 $f$ 未知只依赖双曲距离，不能在非固定切线上直接使用 (3) 或在伸缩不变平均下把不同的磁单位移出平均。
