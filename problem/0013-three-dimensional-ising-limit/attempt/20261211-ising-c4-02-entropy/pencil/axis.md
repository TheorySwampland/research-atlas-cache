# 单零槽余项的整条带估计

ising-02，Lacia。采用[右半平面上盖 (1)](strip.md)、[双槽核 (3)](../infinite/speed.md#公式)和[过零轴 (1)](../infinite/axis.md)的候选输入。对伸缩不变概率也可直接用 07 [双槽核 (2)](../../20261211-ising-c4-07-radial-comparison/wave/speed.md)及 06 [对称余项 (1)](../../20261211-c4-06-exterior-response/scalar/triple.md)。未用多乘子压力式。这里的 $F$ 仅有一槽为零，三槽同号的独立常数不参与。

## 结论

对 $\epsilon=\pm1$ 定义
$$
       p=e^{s/2},\qquad r=\epsilon e^{-s/2},\qquad
       F_\epsilon(s)=F(p,0,-r),\qquad
          P_\epsilon(s)=2(p-r)^2 F_\epsilon(s).
$$
它们从实轴全纯延拓至 $|\Im s|<\pi$。取 $s=x+iy$，$\delta=\min(1,\pi-|y|)$，有
$$
  \boxed{\begin{aligned}
     |P_\epsilon(s)|&\le C\|d\|^2\delta^{-9} e^{-|x|/2},\\
     |F_\epsilon(s)|&\le C\|d\|^2\delta^{-11} e^{-3|x|/2},\\
     |F_\epsilon(s)-B e^{-3s/2}|
           &\le C\|d\|^2\delta^{-7} e^{-2x}
                                    \qquad(x\ge1).
  \end{aligned}}                                                    \tag{1}
$$
因此在 $\Re z,\Re w>0$ 取各自的标准对数，按齐次性定义
$$
      F(z,0,-\epsilon w)=
         e^{-3(\log z+\log w)/2}F_\epsilon(\log z-\log w) .
$$
若 $|z|\ge e|w|$，以 $\delta=\min(1,\pi-|\arg z-\arg w|)$ 计，
$$
        \left|z^3F(z,0,-\epsilon w)-B\right|
                 \le C\|d\|^2\delta^{-7}|w/z|^{1/2}.              \tag{2}
$$
常数不含总剪切谱。固定模型和固定闭子带上，右端 $O(|w/z|^{1/2})$ 可改成 $o(|w/z|^{1/2})$。小量不声称关于模型族一致。

## 对数变量中的方程

记 $U_p=\mathscr R(p)N_p$ 的图值全纯延拓，负半平面用 $U_{-p}=\mathfrak r U_p$。则
$$
       E_\epsilon(s)=\langle\mathsf M U_{\bar p},\mathsf M U_r\rangle
                        +\cosh s\,\langle U_{\bar p},U_r\rangle
$$
在条带内全纯，因第一槽反线性。对 $a>0$ 和复 $p$，$U_{ap}(m)=U_p(m/a)$，先从实轴用全纯唯一性。在两槽分别使用，正好消去 $e^{\pm x/4}$ 和 $e^{\pm 3x/4}$ 的因子。由[半平面式 (1)](strip.md)得
$$
          |E_\epsilon(x+iy)|\le C\|d\|^2\delta^{-9} e^{|x|} .
                                                                    \tag{3}
$$
固定模型和闭子带内，两个内积在 $|x|\to\infty$ 都趋零，且关于 $y$ 一致。确实提取上述相消系数后是对数质量坐标上两个向量的平移配对，平移差为 $x$。以有界支撑向量逼近即可。所需向量关于 $y$ 取值于紧集，故一致性由有限网得到。

按[双槽核 (3)](../infinite/speed.md#公式)或 07 [两槽压力下界 (1)](../../20261211-ising-c4-07-radial-comparison/wave/pressure.md#由两槽能量给逐点下界)的解公式，实轴上有
$$
 \begin{split}
      \sinh^2 s\,P_\epsilon(s)
          ={}&B\left(\cosh(3s/2)-\cosh(s/2)+2s\sinh(s/2)\right)\\
             &-4\int_0^s\sinh((s-t)/2)E_\epsilon(t)dt .
 \end{split}                                                       \tag{4}
$$
两侧在零点的一阶以内数据均为零，直接解二阶方程即得。右边给出全纯函数，除以 $\sinh^2 s$ 在零点可去，带内无其它零点。再除以 $2(p-r)^2$ 时，$\epsilon=-1$ 在带内没有零点。$\epsilon=1$ 只有 $s=0$，此时 $E_+(0)=2B$，两槽常数项相消且函数为偶，故 (4) 右边至少四阶消失。得到整个条带。

## 端点与竖边

取 $x\ge1$，(4) 中先沿实轴到 $x$ 再沿竖线到 $s$。实段积分至多
$C\|d\|^2\int_0^x e^{(x-t)/2}e^t dt\lesssim\|d\|^2 e^x$。
竖段由核的一次零点与 (3) 得 $C\|d\|^2 e^x\delta^{-7}$。因为 $B\lesssim\|d\|^2$，(4) 右边为 $B e^{3s/2}/2+O(\|d\|^2 e^x\delta^{-7})$。在此段 $|\sinh s|\asymp e^x$，$|p-r|\asymp e^{x/2}$。除去两项即得 (1) 的 $x\ge1$ 部分。固定模型在闭子带上，两段积分均为 $o(e^x)$，实段用 (3) 后的消失及可积卷积核，竖段直接使用一致消失。这给 (2) 的加强。负端按实轴的偶性唯一延拓即可。

在 $|x|\le1$ 时，(4) 右边至多 $C\|d\|^2\delta^{-7}$，靠近上下边界除去两项分别至多再付 $\delta^{-2}$。在中间的固定小圆盘，先用圆周上的同一界，再由最大模原理控制可去点。故得 (1)。

## 一份正谱

按[双槽核的正定差](../infinite/speed.md#公式)，$P_--P_+$ 是正定核。其 Fourier 正测度 $\tau$ 按 $\int e^{is\xi}d\tau(\xi)$ 定标，满足
$$
        \int_{L\le |\xi|\le 2L} e^{\pi|\xi|} d\tau(\xi)
                            \le C L^9\|d\|^2\qquad(L\ge1).
$$
由 (1) 在每个固定闭子带有可积的水平上盖，先作 Fourier 围道平移得到 $\tau$ 的密度有任意严格小于 $\pi$ 的指数衰减。于是可在 $s=\pm i(\pi-1/L)$ 用正测度积分，按 (1) 的第一式和非负性即得所示估计。
