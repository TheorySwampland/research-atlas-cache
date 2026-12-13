# 用无限平面上的相对迹取代有限柱余项

沿用[双带乘积 (1)](trace-pair.md)。在无限平面单粒子约定 (1) 下，$K$ 为总方块动量，$q$ 为第二粒子动量。写
$$
       h_K(q)=\omega(K-q)+\omega(q),\qquad
       c_K(q)=\chi(K-q)\chi(q).
$$
只在 $c_K$ 支撑附近使用实动量的这份代表。其它位置可对乘子 $h_K$ 任作正的光滑延拓，不穿入所用小能量区。$J_K$ 表示[有界双份映射 (4)](pair-space.md)的下列归一化版本，
$$
      J_K g=\mathfrak J_K\!
            \left(\frac{c_K(q)g(q)}
                       {\sqrt2\,b(K-q)b(q)}\right).
 \tag{1}
$$
按[时间零 (1)–(3)](packet-frame.md)的记号。$g$ 的范数按 $d\bar q=d^2 q/(2\pi)^2$，$J_K$ 杀掉反对称部分。$\mathrm{Sym}$ 表交换两槽取平均。实际空间的非真空偶转移记为 $e^{-L H_K}$，可按[平移纤维 (1)–(2)](fiber.md)从固定时间的正转移作谱演算。则
$$
   \begin{aligned}
    \mathcal R_L(K)
      &=J_K^* e^{-L H_K}J_K
                         - c_K^2 e^{-L h_K}\mathrm{Sym},\\
    \boxed{\qquad
       \mathcal D_t(L)
           =-2\int_{\mathbb T^2}
                 \operatorname{Tr}\mathcal R_L(K)\,d\bar K
              +O\left((1+\log L)^b e^{-2mL}/L^2\right).
                        \qquad}
   \end{aligned}
 \tag{2}
$$
这里的迹在相对动量空间中取，亦可只在对称子空间取。**两个加项分别不要求可迹**。只在减后取迹。

## 两个自由配对

在有限柱上把 $\langle J_{ij},P_L J_{ij}\rangle$ 展开。$V_i$ 为奇、实，$c_{W,L}(r)=\langle V_0,P_L V_r\rangle$，$r=j-i$。有
$$
 \begin{split}
  2\langle J_{ij},P_L J_{ij}\rangle
    ={}&c_{W,L}(0)^2+c_{W,L}(r)^2\\
       &+\operatorname{cum}(V_i(0),V_j(0),V_i(L),V_j(L)).
 \end{split}
 \tag{3}
$$
括号时间指同一实际平稳过程。$c_{W,L}$ 对换两端不变，直接由自伴和平移。这里 $r=0$ 亦成立。对无限面记
$$
      c_L(r)=\int e^{ip\cdot r}
                      \chi(p)^2 e^{-L\omega(p)}\,d\bar p .
$$
则在格距上极限意义下，对任意固定 $A>0$，
$$
      c_{W,L}(r)=\sum_{d\in W\mathbb Z^2}c_L(r+d)
                                      +O_A(e^{-mL}W^{-A})
 \tag{4}
$$
对 $r$ 的周期代表一致。证明先把两读数截到半径 $W/100$，无限面这一步由奇隙和快速尾只付 $C_A e^{-mL}W^{-A}$。当最近代表的最大范数小于 $W/4$，将两片放入有 $cW$ 缓冲的同一图表，在[有限柱的逼近次序](packet-frame.md#有限柱的使用约定)下，[共同规格 (1)](period.md)给指数小误差。更远时用同一大距离混合估计，两片独立后均值零，误差 $O(e^{-cW})$。其它周期像之和及远代表在真空无限面上的贡献，用光滑乘子的任意阶分部积分
$|c_L(u)|\le C_N e^{-mL}(1+L)^N(1+|u|)^{-N}$
控制。$W\asymp L^3$，故有 (4)。

将 (4) 在有限群上作 Fourier 变换，$c_{W,L}(0)$ 的主项为 $a_W(L)/W^2$。平方和由 Parseval 为
$$
       \sum_{r\in\mathbb Z_W^2} c_{W,L}(r)^2
                  = W^{-2} a_W(2L)+O_A(e^{-2mL}W^{-A}).
$$
窗的四次方改为二次方只动离零有距的动量。于是 (3) 中两个配对按 $i,j$ 求和后恰消掉[三迹 (1)](second.md)的两个自由项，至多留下上述误差。

## 四阶累积量先在位置空间求和

令 $C_L(r,r';z)$ 为无限面 $V_0,V_r$ 在时间零和 $V_z,V_{z+r'}$ 在时间 $L$ 的四阶累积量。对固定 $L$，在三个位置上联合快速下降。和[短段的四个端 (6)](trace-pair.md)相同，截每个读数至水平直径的百分之一，按大水平缝分组，用[任意孔混合](period.md)比较，独立时混合累积量为零。未截部分用任意幂尾。此处不需按时间衰减。同一结论在两组同处时间零也成立。

把有限柱 (3) 的累积量按 $r$ 求和，格距上极限误差至多 $C_A e^{-2mL}W^{-A}$ 地等于
$$
                             \sum_{r\in\mathbb Z^2}C_L(r,r;0).
 \tag{5}
$$
说明所需的**附加时间指数**。无限面上，每一项为居中偶乘积在两面间的配对减去两种奇配对乘积。因此把某个读数换成半径 $D$ 后的尾，整个代价由偶谱底和奇谱底给出 $C_N e^{-2mL}(1+D)^{-N}$。$|r|_\infty<W/4$ 时可以取 $D=\lfloor W/100\rfloor$ 再用同一图表。对其余格柱上的 $r$，有水平距离 $cW$，四阶累积量由横向独立逼近指数小。在无限面剩下的每个 $r$ 用 $D=\lfloor |r|_\infty/100\rfloor$，去尾后用 $C e^{-c|r|}$。三类费用的和即为所称误差。不能把读数的快速幂尾本身当成足够小的指数误差。

## 相对动量迹

在相对动量环上取标准基 $e_r(q)=e^{iq\cdot r}$。按[实际空间的相对位置定义](double.md#实际像与卷积)，$J_K e_r$ 就是 $\Phi_K J_{0r}$。可由两个独立单带的 Fourier 反变换与绝对可和支撑展开核对。于是
$$
       \boxed{\quad
         \langle e_r,\mathcal R_L(K)e_{r'}\rangle
                    =\tfrac12\sum_z e^{-iK\cdot z} C_L(r,r';z).
                 \quad}
 \tag{6}
$$
确实按纤维配对展开时，第一种自由配对为 $c_L(z)c_L(z+r'-r)$，第二种为 $c_L(z+r')c_L(z-r)$。它们的 Fourier 和乘二分之一正给 $c_K^2 e^{-Lh_K}\mathrm{Sym}$。真实配对由平移分解先在几乎处处 $K$ 得到即可。右侧在 $r,r'$ 上联合快速下降，所以减差可迹，迹等于矩阵对角和。对 $K$ 积分时只留 $z=0$，正是 (5) 的一半。结合[实际迹的压缩 (1)](trace-pair.md)和 (3)–(5)，得 (2)。
